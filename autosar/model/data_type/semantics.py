from dataclasses import dataclass, field
from enum import auto
from typing import Any

from autosar.misc import RawStrEnum
from autosar.model.ar_object import ArObject
from autosar.model.base import Limit, LangStr
from autosar.model.element import Element


@dataclass(repr=False)
class CompuConstContent(ArObject):
    """Abstract"""


@dataclass(repr=False)
class CompuConstFormulaContent(CompuConstContent):
    vfs: list[int | float]


@dataclass(repr=False)
class CompuConstNumericContent(CompuConstContent):
    v: int | float | None = None


@dataclass(repr=False)
class CompuConstTextContent(CompuConstContent):
    vt: str | None = None


AnyCompuConstContent = CompuConstFormulaContent | CompuConstNumericContent | CompuConstTextContent


@dataclass(repr=False)
class CompuConst(ArObject):
    content: AnyCompuConstContent | None = None


@dataclass(repr=False)
class CompuNumeratorDenominator(ArObject):
    vs: list[int | float] = field(default_factory=list)


@dataclass(repr=False)
class CompuRationalCoeffs(ArObject):
    compu_numerator: CompuNumeratorDenominator | None = None
    compu_denominator: CompuNumeratorDenominator | None = None


@dataclass(repr=False)
class CompuScaleContents(ArObject):
    """Abstract"""


@dataclass(repr=False)
class CompuScaleConstantContents(CompuScaleContents):
    compu_const: CompuConst | None = None


@dataclass(repr=False)
class CompuScaleRationalFormula(CompuScaleContents):
    compu_rational_coeffs: CompuRationalCoeffs | None = None


AnyCompuScaleContents = CompuScaleConstantContents | CompuScaleRationalFormula


@dataclass(repr=False)
class CompuScale(ArObject):
    lower_limit: Limit | None = None
    upper_limit: Limit | None = None
    symbol: str | None = None
    mask: int | None = None
    compu_inverse_value: CompuConst | None = None
    compu_scale_contents: AnyCompuScaleContents | None = None
    a2l_display_text: str | None = None
    short_label: str | None = None
    desc: LangStr | None = None

    @property
    def text_value(self) -> str | None:
        if not isinstance(self.compu_scale_contents, CompuScaleConstantContents):
            return None
        const = self.compu_scale_contents.compu_const
        if not isinstance(const.compu_const_content_type, CompuConstTextContent):
            return None
        return const.compu_const_content_type.vt

    @property
    def offset(self) -> int | float:
        self._check_rational_formula()
        numerator = self.compu_scale_contents.compu_rational_coeffs.compu_numerator
        if len(numerator.vs) == 0:
            return 0
        return numerator.vs[0]

    @property
    def numerator(self) -> int | float:
        self._check_rational_formula()
        numerator = self.compu_scale_contents.compu_rational_coeffs.compu_numerator
        if len(numerator.vs) < 2:
            return 0
        return numerator.vs[1]

    @property
    def denominator(self) -> int | float:
        self._check_rational_formula()
        denominator = self.compu_scale_contents.compu_rational_coeffs.compu_denominator
        if len(denominator.vs) == 0:
            return 1
        return denominator.vs[0]

    def _check_rational_formula(self):
        if not isinstance(self.compu_scale_contents, CompuScaleRationalFormula):
            raise TypeError('Compu contents must be CompuScaleRationalFormula')
        if self.compu_scale_contents.compu_rational_coeffs is None:
            raise TypeError('Coefficients of the rational function not provided')


@dataclass(repr=False)
class Compu(ArObject):
    compu_scales: list[CompuScale] = field(default_factory=list)
    compu_default_value: CompuConst | None = None


class CompuMethodCategory(RawStrEnum):
    IDENTICAL = auto()
    LINEAR = auto()
    SCALE_LINEAR = auto()
    SCALE_LINEAR_AND_TEXTTABLE = auto()
    RAT_FUNC = auto()
    SCALE_RAT_FUNC = auto()
    SCALE_RATIONAL_AND_TEXTTABLE = auto()
    TEXTTABLE = auto()
    TAB_NOINTP = auto()
    BITFIELD_TEXTTABLE = auto()


class CompuMethod(Element):
    _valid_categories = CompuMethodCategory

    def __init__(
            self,
            display_format: str | None = None,
            unit_ref: str | None = None,
            compu_internal_to_phys: Compu | None = None,
            compu_phys_to_internal: Compu | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.display_format = display_format
        self.unit_ref = unit_ref
        self.compu_internal_to_phys = compu_internal_to_phys
        self.compu_phys_to_internal = compu_phys_to_internal


class PhysicalDimension(Element):
    def __init__(
            self,
            length_exp: int | float = 0,
            mass_exp: int | float = 0,
            time_exp: int | float = 0,
            current_exp: int | float = 0,
            temperature_exp: int | float = 0,
            molar_amount_exp: int | float = 0,
            luminous_intensity_exp: int | float = 0,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.length_exp = length_exp
        self.mass_exp = mass_exp
        self.time_exp = time_exp
        self.current_exp = current_exp
        self.temperature_exp = temperature_exp
        self.molar_amount_exp = molar_amount_exp
        self.luminous_intensity_exp = luminous_intensity_exp

    def __eq__(self, other: Any, /) -> bool:
        if self is other:
            return True
        return (
                type(self) is type(other)
                and self.length_exp == other.length_exp
                and self.mass_exp == other.mass_exp
                and self.time_exp == other.time_exp
                and self.current_exp == other.current_exp
                and self.temperature_exp == other.temperature_exp
                and self.molar_amount_exp == other.molar_amount_exp
                and self.luminous_intensity_exp == other.luminous_intensity_exp
        )


class Unit(Element):
    def __init__(
            self,
            display_name: str | None = None,
            factor_si_to_unit: int | float | None = None,
            offset_si_to_unit: int | float | None = None,
            physical_dimension_ref: str | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.display_name = display_name
        self.factor_si_to_unit = factor_si_to_unit
        self.offset_si_to_unit = offset_si_to_unit
        self.physical_dimension_ref = physical_dimension_ref

    def __eq__(self, other: Any):
        if self is other:
            return True
        return (
                type(self) is type(other)
                and self.name == other.name
                and self.display_name == other.display_name
                and self.factor_si_to_unit == other.factor_si_to_unit
                and self.offset_si_to_unit == other.offset_si_to_unit
                and self.find(self.physical_dimension_ref) == self.find(other.physical_dimension_ref)
        )
