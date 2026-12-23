from enum import auto
from typing import Iterable

from autosar.misc import RawStrEnum, force_not_none
from autosar.model.base import Identifiable
from autosar.model.data_type.datatype import AutosarDataType
from autosar.model.enums import ArraySizeHandlingEnum, ArraySizeSemanticsEnum


class ApplicationCompositeElementCategory(RawStrEnum):
    VALUE = auto()
    VAL_BLK = auto()
    STRUCTURE = auto()
    ARRAY = auto()
    STRING = auto()
    BOOLEAN = auto()
    COM_AXIS = auto()
    RES_AXIS = auto()
    CURVE = auto()
    MAP = auto()
    CUBOID = auto()
    CUBE_4 = auto()
    CUBE_5 = auto()


class ApplicationCompositeElementDataPrototype(Identifiable):
    _valid_categories = ApplicationCompositeElementCategory

    def __init__(
            self,
            type_ref: str | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.type_ref = type_ref


class ApplicationArrayElement(ApplicationCompositeElementDataPrototype):
    def __init__(
            self,
            max_number_of_elements: int | None = None,
            index_data_type_ref: str | None = None,
            array_size_handling: ArraySizeHandlingEnum | None = None,
            array_size_semantics: ArraySizeSemanticsEnum = ArraySizeSemanticsEnum.FIXED_SIZE,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.max_number_of_elements = max_number_of_elements
        self.index_data_type_ref = index_data_type_ref
        self.array_size_handling = array_size_handling
        self.array_size_semantics = array_size_semantics


class ApplicationRecordElement(ApplicationCompositeElementDataPrototype):
    def __init__(
            self,
            is_optional: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.is_optional = is_optional


class ApplicationDataType(AutosarDataType):
    @property
    def compu_method_ref(self) -> str | None:
        try:
            single_props = force_not_none(force_not_none(self.sw_data_def_props).single)
        except ValueError:
            return None
        return single_props.compu_method_ref

    @property
    def data_constraint_ref(self) -> str | None:
        try:
            single_props = force_not_none(force_not_none(self.sw_data_def_props).single)
        except ValueError:
            return None
        return single_props.data_constr_ref

    @property
    def unit_ref(self) -> str | None:
        try:
            single_props = force_not_none(force_not_none(self.sw_data_def_props).single)
        except ValueError:
            return None
        return single_props.unit_ref


class ApplicationPrimitiveDataType(ApplicationDataType):
    pass


class ApplicationCompositeDataType(ApplicationDataType):
    """Abstract"""


class ApplicationArrayDataType(ApplicationCompositeDataType):
    def __init__(
            self,
            element: ApplicationArrayElement | None,  # R
            dynamic_array_size_profile: str | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.element = self._set_parent_single(element)
        self.dynamic_array_size_profile = dynamic_array_size_profile


class ApplicationRecordDataType(ApplicationCompositeDataType):
    def __init__(
            self,
            elements: Iterable[ApplicationRecordElement] | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.elements = self._set_parent(elements)
