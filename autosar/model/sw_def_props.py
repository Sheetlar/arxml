from dataclasses import dataclass, field

from autosar.model.ar_object import ArObject
from autosar.model.atp_variation import PropertySet
from autosar.model.enums import DisplayPresentationEnum, SwCalibrationAccessEnum, SwImplPolicyEnum, ArraySizeSemanticsEnum
from autosar.model.value_spec import ValueSpecification


@dataclass(repr=False)
class SwBitRepresentation(ArObject):
    bit_position: int | None = None
    number_of_bits: int | None = None


@dataclass(repr=False)
class SwPointerTargetProps(ArObject):
    target_category: str | None = None
    sw_data_def_props: 'SwDataDefProps | None' = None
    function_pointer_signature_ref: str | None = None


@dataclass(repr=False)
class MultidimensionalTime(ArObject):
    cse_code: str | None = None
    cse_code_factor: int | None = None


@dataclass(repr=False)
class SwTextProps(ArObject):
    base_type_ref: str | None = None
    array_size_semantics: ArraySizeSemanticsEnum | None = None
    sw_fill_character: int | None = None
    sw_max_text_size: int | None = None


@dataclass(repr=False)
class SwDataDefPropsContent(ArObject):
    base_type_ref: str | None = None
    implementation_data_type_ref: str | None = None
    sw_addr_method_ref: str | None = None
    sw_record_layout_ref: str | None = None
    compu_method_ref: str | None = None
    data_constr_ref: str | None = None
    unit_ref: str | None = None
    value_axis_data_type_ref: str | None = None
    additional_native_type_qualifier: str | None = None
    display_format: str | None = None
    display_presentation: DisplayPresentationEnum | None = None
    step_size: float | None = None
    sw_alignment: int | str | None = None
    sw_calibration_access: SwCalibrationAccessEnum | None = None
    sw_impl_policy: SwImplPolicyEnum | None = None
    sw_intended_resolution: int | float | None = None
    sw_interpolation_method: str | None = None
    sw_is_virtual: bool | None = None
    sw_value_block_size: int | float | None = None
    sw_value_block_size_mult: int | float | None = None
    invalid_value: ValueSpecification | None = None  # type: ignore[type-hints]
    sw_bit_representation: SwBitRepresentation | None = None
    sw_pointer_target_props: SwPointerTargetProps | None = None
    sw_refresh_timing: MultidimensionalTime | None = None
    sw_text_props: SwTextProps | None = None
    annotations: list[ArObject] = field(default_factory=list)  # TODO: Implement Annotation(GeneralAnnotation(ArObject))
    sw_calprm_axis_set: ArObject | None = None  # TODO: Implement SwCalprmAxisSet(ArObject)
    sw_comparison_variables: list[ArObject] = field(default_factory=list)  # TODO: Implement SwVariableRefProxy(ArObject)
    sw_data_dependency: ArObject | None = None  # TODO: Implement SwDataDependency(ArObject)
    sw_host_variable: ArObject | None = None  # TODO: Implement SwVariableRefProxy(ArObject)


class SwDataDefProps(PropertySet[SwDataDefPropsContent]):
    pass
