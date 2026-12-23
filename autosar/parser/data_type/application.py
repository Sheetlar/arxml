from typing import TypeVar
from xml.etree.ElementTree import Element

from autosar.model.data_type.application import (
    ApplicationCompositeElementDataPrototype,
    ApplicationArrayElement,
    ApplicationRecordElement,
    ApplicationPrimitiveDataType,
    ApplicationArrayDataType,
    ApplicationRecordDataType,
)
from autosar.model.enums import ArraySizeHandlingEnum, ArraySizeSemanticsEnum
from autosar.parser.data_type.datatype_parser import AutosarDataTypeParser
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import handler, multiple_with_check

E = TypeVar('E', bound=ApplicationCompositeElementDataPrototype)


class ApplicationCompositeElementParser(IdentifiableParser[E]):
    @handler('TYPE-TREF', param='type_ref')
    def _parse_type(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class ApplicationArrayElementParser(ApplicationCompositeElementParser[ApplicationArrayElement]):
    _returned_type = ApplicationArrayElement

    @handler('MAX-NUMBER-OF-ELEMENTS')
    def _parse_max_number_of_elements(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('INDEX-DATA-TYPE-REF')
    def _parse_index_data_type(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('ARRAY-SIZE-HANDLING')
    def _parse_array_size_handling(self, xml_element: Element) -> ArraySizeHandlingEnum | None:
        return self._parse_enum_node(xml_element, ArraySizeHandlingEnum)

    @handler('ARRAY-SIZE-SEMANTICS')
    def _parse_array_size_semantics(self, xml_element: Element) -> ArraySizeSemanticsEnum | None:
        return self._parse_enum_node(xml_element, ArraySizeSemanticsEnum)


class ApplicationRecordElementParser(ApplicationCompositeElementParser[ApplicationRecordElement]):
    _returned_type = ApplicationRecordElement

    @handler('IS-OPTIONAL')
    def _parse_is_optional(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class ApplicationPrimitiveDataTypeParser(AutosarDataTypeParser[ApplicationPrimitiveDataType]):
    _returned_type = ApplicationPrimitiveDataType


class ApplicationArrayDataTypeParser(AutosarDataTypeParser[ApplicationArrayDataType]):
    _returned_type = ApplicationArrayDataType

    @handler('ELEMENT', required=True)
    def _parse_element(self, xml_element: Element) -> ApplicationArrayElement:
        parser = ApplicationArrayElementParser()
        if (element := parser.parse_element(xml_element)) is None:
            raise ValueError
        return element

    @handler('DYNAMIC-ARRAY-SIZE-PROFILE')
    def _parse_dynamic_array_size_profile(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class ApplicationRecordDataTypeParser(AutosarDataTypeParser[ApplicationRecordDataType]):
    _returned_type = ApplicationRecordDataType

    @handler('ELEMENTS')
    @multiple_with_check(expected_name='APPLICATION-RECORD-ELEMENT')
    def _parse_element(self, xml_element: Element) -> ApplicationRecordElement | None:
        parser = ApplicationRecordElementParser()
        return parser.parse_element(xml_element)
