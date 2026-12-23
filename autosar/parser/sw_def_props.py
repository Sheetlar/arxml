from xml.etree.ElementTree import Element

from autosar.model.enums import (
    DisplayPresentationEnum,
    SwCalibrationAccessEnum,
    SwImplPolicyEnum,
    ArraySizeSemanticsEnum,
)
from autosar.model.sw_def_props import (
    SwBitRepresentation,
    SwPointerTargetProps,
    MultidimensionalTime,
    SwTextProps,
    SwDataDefPropsContent,
    SwDataDefProps,
)
from autosar.model.value_spec import ValueSpecification
from autosar.parser.parser_base import (
    handler,
    not_implemented_handler,
    single_subclass_aggr,
    BasicParser,
    PropertySetParser,
)
from autosar.parser.value_spec_parser import ValueSpecificationParserSelector


class SwBitRepresentationParser(BasicParser[SwBitRepresentation]):
    _returned_type = SwBitRepresentation

    @handler('BIT-POSITION')
    def _parse_bit_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NUMBER-OF-BITS')
    def _parse_number_of_bits(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class SwPointerTargetPropsParser(BasicParser[SwPointerTargetProps]):
    _returned_type = SwPointerTargetProps

    @handler('TARGET-CATEGORY')
    def _parse_target_category(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('SW-DATA-DEF-PROPS')
    def _parse_sw_data_def_props(self, xml_element: Element) -> SwDataDefProps | None:
        parser = SwDataDefPropsParser()
        return parser.parse_element(xml_element)

    @handler('FUNCTION-POINTER-SIGNATURE-REF')
    def _parse_function_pointer_signature(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class MultidimensionalTimeParser(BasicParser[MultidimensionalTime]):
    _returned_type = MultidimensionalTime

    @handler('CSE-CODE')
    def _parse_cse_code(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('CSE-CODE-FACTOR')
    def _parse_cse_code_factor(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class SwTextPropsParser(BasicParser[SwTextProps]):
    _returned_type = SwTextProps

    @handler('BASE-TYPE-REF')
    def _parse_base_type(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('ARRAY-SIZE-SEMANTICS')
    def _parse_array_size_semantics(self, xml_element: Element) -> ArraySizeSemanticsEnum | None:
        return self._parse_enum_node(xml_element, ArraySizeSemanticsEnum)

    @handler('SW-FILL-CHARACTER')
    def _parse_sw_fill_character(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('SW-MAX-TEXT-SIZE')
    def _parse_sw_max_text_size(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class SwDataDefPropsContentParser(BasicParser[SwDataDefPropsContent]):
    _returned_type = SwDataDefPropsContent

    @handler('BASE-TYPE-REF')
    def _parse_base_type(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('IMPLEMENTATION-DATA-TYPE-REF')
    def _parse_implementation_data_type(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('SW-ADDR-METHOD-REF')
    def _parse_sw_addr_method(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('SW-RECORD-LAYOUT-REF')
    def _parse_sw_record_layout(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('COMPU-METHOD-REF')
    def _parse_compu_method(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('DATA-CONSTR-REF')
    def _parse_data_constr(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('UNIT-REF')
    def _parse_unit(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('VALUE-AXIS-DATA-TYPE-REF')
    def _parse_value_axis_data_type(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('ADDITIONAL-NATIVE-TYPE-QUALIFIER')
    def _parse_additional_native_type_qualifier(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('DISPLAY-FORMAT')
    def _parse_display_format(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('DISPLAY-PRESENTATION')
    def _parse_display_presentation(self, xml_element: Element) -> DisplayPresentationEnum | None:
        return self._parse_enum_node(xml_element, DisplayPresentationEnum)

    @handler('STEP-SIZE')
    def _parse_step_size(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('SW-ALIGNMENT')
    def _parse_sw_alignment(self, xml_element: Element) -> int | str | None:
        return self._parse_str_int_node(xml_element)

    @handler('SW-CALIBRATION-ACCESS')
    def _parse_sw_calibration_access(self, xml_element: Element) -> SwCalibrationAccessEnum | None:
        return self._parse_enum_node(xml_element, SwCalibrationAccessEnum)

    @handler('SW-IMPL-POLICY')
    def _parse_sw_impl_policy(self, xml_element: Element) -> SwImplPolicyEnum | None:
        return self._parse_enum_node(xml_element, SwImplPolicyEnum)

    @handler('SW-INTENDED-RESOLUTION')
    def _parse_sw_intended_resolution(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('SW-INTERPOLATION-METHOD')
    def _parse_sw_interpolation_method(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('SW-IS-VIRTUAL')
    def _parse_sw_is_virtual(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('SW-VALUE-BLOCK-SIZE')
    def _parse_sw_value_block_size(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('SW-VALUE-BLOCK-SIZE-MULT')
    def _parse_sw_value_block_size_mult(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('INVALID-VALUE')
    @single_subclass_aggr
    def _parse_invalid_value(self, xml_element: Element) -> ValueSpecification | None:
        parser = ValueSpecificationParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('SW-BIT-REPRESENTATION')
    def _parse_sw_bit_representation(self, xml_element: Element) -> SwBitRepresentation | None:
        parser = SwBitRepresentationParser()
        return parser.parse_element(xml_element)

    @handler('SW-POINTER-TARGET-PROPS')
    def _parse_sw_pointer_target_props(self, xml_element: Element) -> SwPointerTargetProps | None:
        parser = SwPointerTargetPropsParser()
        return parser.parse_element(xml_element)

    @handler('SW-REFRESH-TIMING')
    def _parse_sw_refresh_timing(self, xml_element: Element) -> MultidimensionalTime | None:
        parser = MultidimensionalTimeParser()
        return parser.parse_element(xml_element)

    @handler('SW-TEXT-PROPS')
    def _parse_sw_text_props(self, xml_element: Element) -> SwTextProps | None:
        parser = SwTextPropsParser()
        return parser.parse_element(xml_element)

    @not_implemented_handler('ANNOTATIONS')  # @eval_children@multiple
    def _parse_annotation(self, xml_element: Element):
        ...

    @not_implemented_handler('SW-CALPRM-AXIS-SET')
    def _parse_sw_calprm_axis_set(self, xml_element: Element):
        ...

    @not_implemented_handler('SW-COMPARISON-VARIABLES')  # @eval_children@multiple_with_check
    def _parse_sw_comparison_variable(self, xml_element: Element):
        ...

    @not_implemented_handler('SW-DATA-DEPENDENCY')
    def _parse_sw_data_dependency(self, xml_element: Element):
        ...

    @not_implemented_handler('SW-HOST-VARIABLE')
    def _parse_sw_host_variable(self, xml_element: Element):
        ...


class SwDataDefPropsParser(PropertySetParser[SwDataDefProps, SwDataDefPropsContent]):
    _returned_type = SwDataDefProps
    _variant_parser_type = SwDataDefPropsContentParser
    _tag = 'SW-DATA-DEF-PROPS'
