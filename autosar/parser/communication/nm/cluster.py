from typing import TypeVar
from xml.etree.ElementTree import Element

from autosar.model.communication.can import CanNmCluster
from autosar.model.communication.ethernet.udp_nm import UdpNmCluster
from autosar.model.communication.flexray import FlexrayNmCluster
from autosar.model.communication.j1939 import J1939NmCluster
from autosar.model.communication.lin import LinNmCluster
from autosar.model.communication.nm import AnyNmNode, NmCluster
from autosar.parser.communication.nm.node import NmNodeParserSelector
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import handler, multiple, ParserSelector

C = TypeVar('C', bound=NmCluster)


class NmClusterParser(IdentifiableParser[C]):
    @handler('COMMUNICATION-CLUSTER-REF')
    def _parse_communication_cluster(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('NM-NODES')
    @multiple
    def _parse_nm_node(self, xml_element: Element) -> AnyNmNode | None:
        parser = NmNodeParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('NM-LIGHT-TIMEOUT')
    def _parse_nm_light_timeout(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-CHANNEL-SLEEP-MASTER')
    def _parse_nm_channel_sleep_master(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-NODE-DETECTION-ENABLED')
    def _parse_nm_node_detection_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-NODE-ID-ENABLED')
    def _parse_nm_node_id_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-PNC-PARTICIPATION')
    def _parse_nm_pnc_participation(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-REPEAT-MSG-IND-ENABLED')
    def _parse_nm_repeat_msg_ind_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-SYNCHRONIZING-NETWORK')
    def _parse_nm_synchronizing_network(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('PNC-CLUSTER-VECTOR-LENGTH')
    def _parse_pnc_cluster_vector_length(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class CanNmClusterParser(NmClusterParser[CanNmCluster]):
    _returned_type = CanNmCluster

    @handler('NM-BUSLOAD-REDUCTION-ACTIVE')
    def _parse_nm_busload_reduction_active(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-IMMEDIATE-NM-TRANSMISSIONS')
    def _parse_nm_immediate_nm_transmissions(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-MESSAGE-TIMEOUT-TIME')
    def _parse_nm_message_timeout_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-MSG-CYCLE-TIME')
    def _parse_nm_msg_cycle_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-NETWORK-TIMEOUT')
    def _parse_nm_network_timeout(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-REMOTE-SLEEP-INDICATION-TIME')
    def _parse_nm_remote_sleep_indication_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-REPEAT-MESSAGE-TIME')
    def _parse_nm_repeat_message_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-WAIT-BUS-SLEEP-TIME')
    def _parse_nm_wait_bus_sleep_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-CAR-WAKE-UP-BIT-POSITION')
    def _parse_nm_car_wake_up_bit_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-CAR-WAKE-UP-FILTER-NODE-ID')
    def _parse_nm_car_wake_up_filter_node_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-CBV-POSITION')
    def _parse_nm_cbv_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-NID-POSITION')
    def _parse_nm_nid_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-IMMEDIATE-NM-CYCLE-TIME')
    def _parse_nm_immediate_nm_cycle_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-PN-HANDLE-MULTIPLE-NETWORK-REQUESTS')
    def _parse_nm_pn_handle_multiple_network_requests(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class FlexrayNmClusterParser(NmClusterParser[FlexrayNmCluster]):
    _returned_type = FlexrayNmCluster

    @handler('NM-DATA-CYCLE')
    def _parse_nm_data_cycle(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-REPETITION-CYCLE')
    def _parse_nm_repetition_cycle(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-VOTING-CYCLE')
    def _parse_nm_voting_cycle(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-REMOTE-SLEEP-INDICATION-TIME')
    def _parse_nm_remote_sleep_indication_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-REPEAT-MESSAGE-TIME')
    def _parse_nm_repeat_message_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-MAIN-FUNCTION-PERIOD')
    def _parse_nm_main_function_period(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-CAR-WAKE-UP-BIT-POSITION')
    def _parse_nm_car_wake_up_bit_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-CAR-WAKE-UP-FILTER-NODE-ID')
    def _parse_nm_car_wake_up_filter_node_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-CAR-WAKE-UP-FILTER-ENABLED')
    def _parse_nm_car_wake_up_filter_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-CAR-WAKE-UP-RX-ENABLED')
    def _parse_nm_car_wake_up_rx_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class UdpNmClusterParser(NmClusterParser[UdpNmCluster]):
    _returned_type = UdpNmCluster

    @handler('NM-MSG-CYCLE-TIME')
    def _parse_nm_msg_cycle_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-NETWORK-TIMEOUT')
    def _parse_nm_network_timeout(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-REMOTE-SLEEP-INDICATION-TIME')
    def _parse_nm_remote_sleep_indication_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-REPEAT-MESSAGE-TIME')
    def _parse_nm_repeat_message_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-WAIT-BUS-SLEEP-TIME')
    def _parse_nm_wait_bus_sleep_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-CBV-POSITION')
    def _parse_nm_cbv_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-NID-POSITION')
    def _parse_nm_nid_position(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-IMMEDIATE-NM-TRANSMISSIONS')
    def _parse_nm_immediate_nm_transmissions(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-IMMEDIATE-NM-CYCLE-TIME')
    def _parse_nm_immediate_nm_cycle_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-MESSAGE-TIMEOUT-TIME')
    def _parse_nm_message_timeout_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-PN-HANDLE-MULTIPLE-NETWORK-REQUESTS')
    def _parse_nm_pn_handle_multiple_network_requests(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('VLAN-REF')
    def _parse_vlan(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class J1939NmClusterParser(NmClusterParser[J1939NmCluster]):
    _returned_type = J1939NmCluster

    @handler('ADDRESS-CLAIM-ENABLED')
    def _parse_address_claim_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('USES-DYNAMIC-ADDRESSING')
    def _parse_uses_dynamic_addressing(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class LinNmClusterParser(NmClusterParser[LinNmCluster]):
    _returned_type = LinNmCluster


class NmClusterParserSelector(ParserSelector[C]):
    _tag_map = {
        'CAN-NM-CLUSTER': CanNmClusterParser,
        'FLEXRAY-NM-CLUSTER': FlexrayNmClusterParser,
        'UDP-NM-CLUSTER': UdpNmClusterParser,
        'J-1939-NM-CLUSTER': J1939NmClusterParser,
        'LIN-NM-CLUSTER': LinNmClusterParser,
    }
