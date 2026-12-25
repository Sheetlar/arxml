from abc import ABC

from autosar.extractor.conversion import (
    AnyConversion,
    LinearConversion,
    NumericConversion,
    ConversionInterval,
    NumericAndMapConversion,
    ConstantConversion,
    RationalConversion,
    MapConversion,
    BitfieldConversion,
)
from autosar.extractor.data import Signal, DataType, Unit
from autosar.extractor.system.extractor_base import AbstractExtractor, ArxmlExtractionError
from autosar.misc import force_not_none as fnn, force_type as ft
from autosar.model.data_type.semantics import CompuScaleRationalFormula, CompuScaleConstantContents, Unit as ArUnit, CompuMethod, CompuMethodCategory
from autosar.model.data_type.datatype import SwBaseType, BaseTypeEncoding
from autosar.model.communication.signal import ISignal, SystemSignal, ISignalGroup
from autosar.model.enums import DataTypePolicyEnum, ISignalTypeEnum


class SignalExtractionModule(AbstractExtractor, ABC):
    def _build_signal_groups(self):
        self._signal_groups = []
        try:
            groups: list[ISignalGroup] = self.fibex_elements[ISignalGroup]
        except KeyError:
            self._logger.debug('No signal groups found')
            return None
        return groups  # TODO: Handle groups

    def _build_signals(self):
        try:
            signals: list[ISignal] = self.fibex_elements[ISignal]
        except KeyError:
            raise ArxmlExtractionError('No signals found')
        self._logger.debug(f'Building {len(signals)} signals')
        self._signals: list[Signal] = []
        for signal in signals:
            match signal.data_type_policy.lower():
                case DataTypePolicyEnum.LEGACY | DataTypePolicyEnum.OVERRIDE:
                    signal_name, dt, compu, unit = self._extract_simple_signal(signal)
                case DataTypePolicyEnum.NETWORK_REPRESENTATION_FROM_COM_SPEC:
                    self._logger.warning(f'ComSpec is not supported, signal {signal.name} will be ignored')
                    continue
                case DataTypePolicyEnum.TRANSFORMING_I_SIGNAL:
                    self._logger.warning(f'ComSpec is not supported, signal {signal.name} will be ignored')
                    continue
                case _:
                    self._logger.warning(f'Signal {signal.name} has unknown type policy {signal.data_type_policy}, ignoring')
                    continue

            self._signals.append(Signal(
                identifier=signal.ref,
                alias=signal.system_signal_ref,
                name=signal_name,
                bit_length=signal.length,
                dtype=dt,
                conversion=compu,
                unit=unit,
            ))

    def _extract_simple_signal(self, signal: ISignal):
        system_signal: SystemSignal = fnn(self._find(signal.system_signal_ref))
        net_props = fnn(signal.network_representation_props).single
        phys_props = fnn(system_signal.physical_props).single
        if net_props is None or phys_props is None:
            self._logger.warning(f'Variable network props are not supported, skipping signal {signal.name}')
            return system_signal.name, None, None, None
        base_type: SwBaseType = fnn(self._find(net_props.base_type_ref))
        compu: CompuMethod = fnn(self._find(phys_props.compu_method_ref))
        try:
            unit_ref = fnn(fnn(system_signal.physical_props).single).unit_ref or compu.unit_ref
        except (AttributeError, ValueError):
            unit_ref = compu.unit_ref
        dtype = DataType(
            name=fnn(base_type.name),
            declaration=base_type.native_declaration,
            size=fnn(base_type.base_type_size),
            encoding=ft(base_type.base_type_encoding, BaseTypeEncoding),
            is_array=signal.i_signal_type is ISignalTypeEnum.ARRAY,
        )
        conversion = self._extract_compu(compu)
        unit = self._extract_unit(unit_ref)
        return system_signal.name, dtype, conversion, unit

    def _extract_unit(self, unit_ref: str | None) -> Unit | None:
        if unit_ref is None:
            return None
        unit: ArUnit | None = self._find(unit_ref)
        if unit is None:
            return None
        return Unit(
            symbol=fnn(unit.display_name),
            unit_factor=unit.factor_si_to_unit,
            unit_offset=unit.offset_si_to_unit,
        )

    def _extract_compu(self, compu: CompuMethod) -> AnyConversion | None:
        if not isinstance(compu_cat := compu.category, CompuMethodCategory):
            self._logger.warning(f'Unexpected CompuMethod category "{compu_cat}", defaulting to IDENTICAL')
            return None
        match compu_cat:
            case CompuMethodCategory.IDENTICAL:
                return None
            case CompuMethodCategory.LINEAR:
                c = fnn(compu.compu_internal_to_phys).compu_scales[0]
                return LinearConversion(c.numerator / c.denominator, c.offset / c.denominator)
            case CompuMethodCategory.SCALE_LINEAR:
                return NumericConversion((
                    ConversionInterval(
                        min=fnn(scale.lower_limit).base(),
                        max=fnn(scale.upper_limit).base(),
                        convertion=LinearConversion(scale.numerator / scale.denominator, scale.offset / scale.denominator),
                    )
                    for scale in fnn(compu.compu_internal_to_phys).compu_scales
                ))
            case CompuMethodCategory.SCALE_LINEAR_AND_TEXTTABLE:
                return NumericAndMapConversion(
                    numeric_intervals=(
                        ConversionInterval(
                            min=fnn(scale.lower_limit).base(),
                            max=fnn(scale.upper_limit).base(),
                            convertion=LinearConversion(scale.numerator / scale.denominator, scale.offset / scale.denominator),
                        )
                        for scale in fnn(compu.compu_internal_to_phys).compu_scales
                        if isinstance(scale.compu_scale_contents, CompuScaleRationalFormula)
                    ),
                    map_intervals=(
                        ConversionInterval(
                            min=fnn(scale.lower_limit).base(),
                            max=fnn(scale.upper_limit).base(),
                            convertion=ConstantConversion(scale.text_value),
                        )
                        for scale in fnn(compu.compu_internal_to_phys).compu_scales
                        if isinstance(scale.compu_scale_contents, CompuScaleConstantContents)
                    ),
                )
            case CompuMethodCategory.RAT_FUNC:
                c = fnn(compu.compu_internal_to_phys).compu_scales[0]
                return RationalConversion(
                    fnn(c.compu_scale_contents).compu_rational_coeffs.compu_numerator.vs,
                    fnn(c.compu_scale_contents).compu_rational_coeffs.compu_denominator.vs,
                )
            case CompuMethodCategory.SCALE_RAT_FUNC:
                return NumericConversion((
                    ConversionInterval(
                        min=fnn(scale.lower_limit).base(),
                        max=fnn(scale.upper_limit).base(),
                        convertion=RationalConversion(
                            fnn(fnn(scale.compu_scale_contents.compu_rational_coeffs).compu_numerator).vs,
                            fnn(fnn(scale.compu_scale_contents.compu_rational_coeffs).compu_denominator).vs,
                        )
                    )
                    for scale in fnn(compu.compu_internal_to_phys).compu_scales
                    if isinstance(scale.compu_scale_contents, CompuScaleRationalFormula)
                ))
            case CompuMethodCategory.SCALE_RATIONAL_AND_TEXTTABLE:
                return NumericAndMapConversion(
                    numeric_intervals=(
                        ConversionInterval(
                            min=fnn(scale.lower_limit).base(),
                            max=fnn(scale.upper_limit).base(),
                            convertion=RationalConversion(
                                fnn(fnn(fnn(scale.compu_scale_contents.compu_rational_coeffs).compu_numerator).vs),
                                fnn(fnn(fnn(scale.compu_scale_contents.compu_rational_coeffs).compu_denominator).vs),
                            )
                        )
                        for scale in fnn(compu.compu_internal_to_phys).compu_scales
                        if isinstance(scale.compu_scale_contents, CompuScaleRationalFormula)
                    ),
                    map_intervals=(
                        ConversionInterval(
                            min=fnn(scale.lower_limit).base(),
                            max=fnn(scale.upper_limit).base(),
                            convertion=ConstantConversion(scale.text_value),
                        )
                        for scale in fnn(compu.compu_internal_to_phys).compu_scales
                        if isinstance(scale.compu_scale_contents, CompuScaleConstantContents)
                    ),
                )
            case CompuMethodCategory.TEXTTABLE:
                return MapConversion((
                    ConversionInterval(
                        min=fnn(scale.lower_limit).base(),
                        max=fnn(scale.upper_limit).base(),
                        convertion=ConstantConversion(scale.text_value),
                    )
                    for scale in fnn(compu.compu_internal_to_phys).compu_scales
                ))
            case CompuMethodCategory.TAB_NOINTP:
                return MapConversion((
                    ConversionInterval(
                        min=fnn(scale.lower_limit).base(),
                        max=fnn(scale.upper_limit).base(),
                        convertion=ConstantConversion(fnn(scale.compu_scale_contents.compu_const).content.v),
                    )
                    for scale in fnn(compu.compu_internal_to_phys).compu_scales
                    if isinstance(scale.compu_scale_contents, CompuScaleConstantContents)
                ))
            case CompuMethodCategory.BITFIELD_TEXTTABLE:
                return BitfieldConversion((
                    (
                        fnn(scale.mask),
                        ConversionInterval(
                            min=fnn(scale.lower_limit).base(),
                            max=fnn(scale.upper_limit).base(),
                            convertion=ConstantConversion(scale.text_value),
                        ),
                    )
                    for scale in fnn(compu.compu_internal_to_phys).compu_scales
                ))
