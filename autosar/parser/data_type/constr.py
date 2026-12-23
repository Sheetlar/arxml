from xml.etree.ElementTree import Element

from autosar.model.base import Limit
from autosar.model.data_type.datatype import PhysConstrs, InternalConstrs, DataConstrRule, DataConstr
from autosar.model.enums import MonotonyEnum
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import BasicParser, handler, multiple_with_check


class PhysConstrsParser(BasicParser[PhysConstrs]):
    _returned_type = PhysConstrs

    @handler('LOWER-LIMIT')
    def _parse_lower_limit(self, xml_element: Element) -> Limit | None:
        return self._parse_limit(xml_element)

    @handler('UPPER-LIMIT')
    def _parse_upper_limit(self, xml_element: Element) -> Limit | None:
        return self._parse_limit(xml_element)

    @handler('MAX-DIFF')
    def _parse_max_diff(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('MAX-GRADIENT')
    def _parse_max_gradient(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('MONOTONY')
    def _parse_monotony(self, xml_element: Element) -> MonotonyEnum | None:
        return self._parse_enum_node(xml_element, MonotonyEnum)

    @handler('UNIT-REF')
    def _parse_unit(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class InternalConstrsParser(BasicParser[InternalConstrs]):
    _returned_type = InternalConstrs

    @handler('LOWER-LIMIT')
    def _parse_lower_limit(self, xml_element: Element) -> Limit | None:
        return self._parse_limit(xml_element)

    @handler('UPPER-LIMIT')
    def _parse_upper_limit(self, xml_element: Element) -> Limit | None:
        return self._parse_limit(xml_element)

    @handler('MAX-DIFF')
    def _parse_max_diff(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('MAX-GRADIENT')
    def _parse_max_gradient(self, xml_element: Element) -> int | float | None:
        return self._parse_number_node(xml_element)

    @handler('MONOTONY')
    def _parse_monotony(self, xml_element: Element) -> MonotonyEnum | None:
        return self._parse_enum_node(xml_element, MonotonyEnum)


class DataConstrRuleParser(BasicParser[DataConstrRule]):
    _returned_type = DataConstrRule

    @handler('CONSTR-LEVEL')
    def _parse_constr_level(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('PHYS-CONSTRS')
    def _parse_phys_constrs(self, xml_element: Element) -> PhysConstrs | None:
        parser = PhysConstrsParser()
        return parser.parse_element(xml_element)

    @handler('INTERNAL-CONSTRS')
    def _parse_internal_constrs(self, xml_element: Element) -> InternalConstrs | None:
        parser = InternalConstrsParser()
        return parser.parse_element(xml_element)


class DataConstrParser(IdentifiableParser[DataConstr]):
    _returned_type = DataConstr

    @handler('DATA-CONSTR-RULES')
    @multiple_with_check
    def _parse_data_constr_rule(self, xml_element: Element) -> DataConstrRule | None:
        parser = DataConstrRuleParser()
        return parser.parse_element(xml_element)
