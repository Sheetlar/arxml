from typing import Any
from xml.etree.ElementTree import Element

from autosar.model.base import Limit, LangStr
from autosar.model.data_type.semantics import (
    CompuConstFormulaContent,
    CompuConstNumericContent,
    CompuConstTextContent,
    CompuConst,
    CompuNumeratorDenominator,
    CompuRationalCoeffs,
    CompuScaleConstantContents,
    CompuScaleRationalFormula,
    CompuScale,
    Compu,
    CompuMethod,
    PhysicalDimension,
    Unit,
)
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import (
    handler,
    multiple_with_check,
    eval_children,
    skip_return,
    BasicParser,
)


class CompuConstParser(BasicParser[CompuConst]):
    _returned_type = CompuConst

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._vfs: list[int | float] = []

    def _update_kwargs(self, kwargs: dict[str, Any]) -> dict[str, Any]:
        if len(self._vfs) > 0:
            kwargs['content'] = CompuConstFormulaContent(self._vfs)
        return kwargs

    @handler('VF')
    @skip_return
    def _parse_formula_content(self, xml_element: Element) -> None:
        vf = self._parse_number_node(xml_element)
        if vf is not None:
            self._vfs.append(vf)

    @handler('V', param='content')
    def _parse_numeric_content(self, xml_element: Element) -> CompuConstNumericContent:
        return CompuConstNumericContent(self._parse_number_node(xml_element))

    @handler('VT', param='content')
    def _parse_text_content(self, xml_element: Element) -> CompuConstTextContent:
        return CompuConstTextContent(self._parse_text_node(xml_element))


class CompuNumeratorDenominatorParser(BasicParser[CompuNumeratorDenominator]):
    _returned_type = CompuNumeratorDenominator

    @handler('V', param='vs', multi=True)
    def _parse_v(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)


class CompuRationalCoeffsParser(BasicParser[CompuRationalCoeffs]):
    _returned_type = CompuRationalCoeffs

    @handler('COMPU-NUMERATOR')
    def _parse_compu_numerator(self, xml_element: Element) -> CompuNumeratorDenominator | None:
        parser = CompuNumeratorDenominatorParser()
        return parser.parse_element(xml_element)

    @handler('COMPU-DENOMINATOR')
    def _parse_compu_denominator(self, xml_element: Element) -> CompuNumeratorDenominator | None:
        parser = CompuNumeratorDenominatorParser()
        return parser.parse_element(xml_element)


class CompuScaleParser(BasicParser[CompuScale]):
    _returned_type = CompuScale

    @handler('LOWER-LIMIT')
    def _parse_lower_limit(self, xml_element: Element) -> Limit | None:
        return self._parse_limit(xml_element)

    @handler('UPPER-LIMIT')
    def _parse_upper_limit(self, xml_element: Element) -> Limit | None:
        return self._parse_limit(xml_element)

    @handler('SYMBOL')
    def _parse_symbol(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('MASK')
    def _parse_mask(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('COMPU-INVERSE-VALUE')
    def _parse_compu_inverse_value(self, xml_element: Element) -> CompuConst | None:
        parser = CompuConstParser()
        return parser.parse_element(xml_element)

    @handler('COMPU-CONST', param='compu_scale_contents')
    def _parse_compu_const(self, xml_element: Element) -> CompuScaleConstantContents:
        parser = CompuConstParser()
        const = parser.parse_element(xml_element)
        return CompuScaleConstantContents(const)

    @handler('COMPU-RATIONAL-COEFFS', param='compu_scale_contents')
    def _parse_compu_rational_coeffs(self, xml_element: Element) -> CompuScaleRationalFormula:
        parser = CompuRationalCoeffsParser()
        coeffs = parser.parse_element(xml_element)
        return CompuScaleRationalFormula(coeffs)

    @handler('A-2-L-DISPLAY-TEXT', param='a2l_display_text')
    def _parse_a2l_display_text(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('SHORT-LABEL')
    def _parse_short_label(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('DESC')
    def _parse_desc(self, xml_element: Element) -> LangStr | None:
        return self._parse_lang_string(xml_element, l_num=2)


class CompuParser(BasicParser[Compu]):
    _returned_type = Compu

    @handler('COMPU-SCALES')
    @eval_children
    @multiple_with_check
    def _parse_compu_scale(self, xml_element: Element) -> CompuScale | None:
        parser = CompuScaleParser()
        return parser.parse_element(xml_element)

    @handler('COMPU-DEFAULT-VALUE')
    def _parse_compu_default_value(self, xml_element: Element) -> CompuConst | None:
        parser = CompuConstParser()
        return parser.parse_element(xml_element)


class CompuMethodParser(IdentifiableParser[CompuMethod]):
    _returned_type = CompuMethod

    @handler('DISPLAY-FORMAT')
    def _parse_display_format(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('UNIT-REF')
    def _parse_unit(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('COMPU-INTERNAL-TO-PHYS')
    def _parse_compu_internal_to_phys(self, xml_element: Element) -> Compu | None:
        parser = CompuParser()
        return parser.parse_element(xml_element)

    @handler('COMPU-PHYS-TO-INTERNAL')
    def _parse_compu_phys_to_internal(self, xml_element: Element) -> Compu | None:
        parser = CompuParser()
        return parser.parse_element(xml_element)


class PhysicalDimensionParser(IdentifiableParser[PhysicalDimension]):
    _returned_type = PhysicalDimension

    @handler('LENGTH-EXP')
    def _parse_length_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('MASS-EXP')
    def _parse_mass_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('TIME-EXP')
    def _parse_time_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('CURRENT-EXP')
    def _parse_current_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('TEMPERATURE-EXP')
    def _parse_temperature_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('MOLAR-AMOUNT-EXP')
    def _parse_molar_amount_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('LUMINOUS-INTENSITY-EXP')
    def _parse_luminous_intensity_exp(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)


class UnitParser(IdentifiableParser[Unit]):
    _returned_type = Unit

    @handler('DISPLAY-NAME')
    def _parse_display_name(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('FACTOR-SI-TO-UNIT')
    def _parse_factor_si_to_unit(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('OFFSET-SI-TO-UNIT')
    def _parse_offset_si_to_unit(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('PHYSICAL-DIMENSION-REF')
    def _parse_physical_dimension(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)
