from typing import TypeVar
from xml.etree.ElementTree import Element

from autosar.model.communication.can import CanNmNode
from autosar.model.communication.ethernet.udp_nm import UdpNmNode
from autosar.model.communication.flexray import FlexrayNmNode
from autosar.model.communication.j1939 import J1939NmNode, J1939NodeName
from autosar.model.communication.nm import NmNode
from autosar.model.enums import NmCoordinatorRoleEnum, NmVariantEnum, J1939NmAddressConfigurationCapabilityEnum
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import handler, multiple_with_check, BasicParser, ParserSelector

N = TypeVar('N', bound=NmNode)


class J1939NodeNameParser(BasicParser[J1939NodeName]):
    _returned_type = J1939NodeName

    @handler('ARBITRARY-ADDRESS-CAPABLE', required=True)
    def _parse_arbitrary_address_capable(self, xml_element: Element) -> bool:
        if (aac := self._parse_boolean_node(xml_element)) is None:
            raise ValueError
        return aac

    @handler('ECU-INSTANCE', required=True)
    def _parse_ecu_instance(self, xml_element: Element) -> int:
        if (inst := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return inst

    @handler('FUNCTION', required=True)
    def _parse_function(self, xml_element: Element) -> int:
        if (fun := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return fun

    @handler('FUNCTION-INSTANCE', required=True)
    def _parse_function_instance(self, xml_element: Element) -> int:
        if (inst := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return inst

    @handler('IDENTITIY-NUMBER', param='identity_number', required=True)
    def _parse_identity_number(self, xml_element: Element) -> int:
        if (num := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return num

    @handler('INDUSTRY-GROUP', required=True)
    def _parse_industry_group(self, xml_element: Element) -> int:
        if (grp := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return grp

    @handler('MANUFACTURER-CODE', required=True)
    def _parse_manufacturer_code(self, xml_element: Element) -> int:
        if (code := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return code

    @handler('VEHICLE-SYSTEM', required=True)
    def _parse_vehicle_system(self, xml_element: Element) -> int:
        if (vs := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return vs

    @handler('VEHICLE-SYSTEM-INSTANCE', required=True)
    def _parse_vehicle_system_instance(self, xml_element: Element) -> int:
        if (inst := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return inst


class NmNodeParser(IdentifiableParser[N]):
    @handler('CONTROLLER-REF')
    def _parse_controller(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('NM-IF-ECU-REF')
    def _parse_nm_if_ecu(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('RX-NM-PDU-REFS')
    @multiple_with_check
    def _parse_rx_nm_pdu(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('TX-NM-PDU-REFS')
    @multiple_with_check
    def _parse_tx_nm_pdu(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('NM-COORD-CLUSTER')
    def _parse_nm_coord_cluster(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-COORDINATOR-ROLE')
    def _parse_nm_coordinator_role(self, xml_element: Element) -> NmCoordinatorRoleEnum | None:
        return self._parse_enum_node(xml_element, NmCoordinatorRoleEnum)

    @handler('NM-NODE-ID')
    def _parse_nm_node_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-PASSIVE-MODE-ENABLED')
    def _parse_nm_passive_mode_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-VARIANT')
    def _parse_nm_variant(self, xml_element: Element) -> NmVariantEnum | None:
        return self._parse_enum_node(xml_element, NmVariantEnum)


class CanNmNodeParser(NmNodeParser[CanNmNode]):
    _returned_type = CanNmNode

    @handler('ALL-NM-MESSAGES-KEEP-AWAKE')
    def _parse_all_nm_messages_keep_awake(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-CAR-WAKE-UP-FILTER-ENABLED')
    def _parse_nm_car_wake_up_filter_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-CAR-WAKE-UP-RX-ENABLED')
    def _parse_nm_car_wake_up_rx_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-MSG-CYCLE-OFFSET')
    def _parse_nm_msg_cycle_offset(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-MSG-REDUCED-TIME')
    def _parse_nm_msg_reduced_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)


class FlexrayNmNodeParser(NmNodeParser[FlexrayNmNode]):
    _returned_type = FlexrayNmNode


class UdpNmNodeParser(NmNodeParser[UdpNmNode]):
    _returned_type = UdpNmNode

    @handler('NM-MSG-CYCLE-OFFSET', required=True)
    def _parse_nm_msg_cycle_offset(self, xml_element: Element) -> float:
        if (off := self._parse_float_node(xml_element)) is None:
            raise ValueError
        return off

    @handler('ALL-NM-MESSAGES-KEEP-AWAKE')
    def _parse_all_nm_messages_keep_awake(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class J1939NmNodeParser(NmNodeParser[J1939NmNode]):
    _returned_type = J1939NmNode

    @handler('ADDRESS-CONFIGURATION-CAPABILITY')
    def _parse_address_configuration_capability(self, xml_element: Element) -> J1939NmAddressConfigurationCapabilityEnum | None:
        return self._parse_enum_node(xml_element, J1939NmAddressConfigurationCapabilityEnum)

    @handler('J-1939-NODE-REF')
    def _parse_j1939_node(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('NODE-NAME')
    def _parse_node_name(self, xml_element: Element) -> J1939NodeName | None:
        parser = J1939NodeNameParser()
        return parser.parse_element(xml_element)


class NmNodeParserSelector(ParserSelector[N]):
    _tag_map = {
        'CAN-NM-NODE': CanNmNodeParser,
        'FLEXRAY-NM-NODE': FlexrayNmNodeParser,
        'UDP-NM-NODE': UdpNmNodeParser,
        'J-1939-NM-NODE': J1939NmNodeParser,
    }
