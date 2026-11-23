from xml.etree.ElementTree import Element

from autosar.model.communication.can import CanNmEcu
from autosar.model.communication.ethernet.udp_nm import UdpNmEcu
from autosar.model.communication.flexray import FlexrayNmEcu
from autosar.model.communication.j1939 import J1939NmEcu
from autosar.model.communication.nm import AnyBusspecificNmEcu, NmCoordinator, NmEcu
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import (
    handler,
    multiple_with_check,
    multiple,
    eval_children,
    BasicParser,
    ParserSelector,
)


class NmCoordinatorParser(BasicParser[NmCoordinator]):
    _returned_type = NmCoordinator

    @handler('INDEX')
    def _parse_index(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('NM-COORD-SYNC-SUPPORT')
    def _parse_nm_coord_sync_support(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-GLOBAL-COORDINATOR-TIME')
    def _parse_nm_global_coordinator_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-NODE-REFS')
    @eval_children
    @multiple_with_check
    def _parse_nm_node(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class CanNmEcuParser(BasicParser[CanNmEcu]):
    _returned_type = CanNmEcu


class FlexrayNmEcuParser(BasicParser[FlexrayNmEcu]):
    _returned_type = FlexrayNmEcu

    @handler('NM-HW-VOTE-ENABLED')
    def _parse_nm_hw_vote_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-MAIN-FUNCTION-ACROSS-FR-CYCLE')
    def _parse_nm_main_function_across_fr_cycle(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class UdpNmEcuParser(BasicParser[UdpNmEcu]):
    _returned_type = UdpNmEcu


class J1939NmEcuParser(BasicParser[J1939NmEcu]):
    _returned_type = J1939NmEcu


class BusSpecificNmEcuParserSelector(ParserSelector[AnyBusspecificNmEcu]):
    _tag_map = {
        'CAN-NM-ECU': CanNmEcuParser,
        'FLEXRAY-NM-ECU': FlexrayNmEcuParser,
        'UDP-NM-ECU': UdpNmEcuParser,
        'J-1939-NM-ECU': J1939NmEcuParser,
    }


class NmEcuParser(IdentifiableParser[NmEcu]):
    _returned_type = NmEcu

    @handler('ECU-INSTANCE-REF', required=True)
    def _parse_ecu_instance(self, xml_element: Element) -> str:
        if (ref := self._parse_text_node(xml_element)) is None:
            raise ValueError
        return ref

    @handler('BUS-DEPENDENT-NM-ECUS')
    @multiple
    def _parse_bus_dependent_nm_ecu(self, xml_element: Element) -> AnyBusspecificNmEcu | None:
        parser = BusSpecificNmEcuParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('NM-COORDINATOR')
    def _parse_nm_coordinator(self, xml_element: Element) -> NmCoordinator | None:
        parser = NmCoordinatorParser()
        return parser.parse_element(xml_element)

    @handler('NM-CYCLETIME-MAIN-FUNCTION')
    def _parse_nm_cycletime_main_function(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('NM-BUS-SYNCHRONIZATION-ENABLED')
    def _parse_nm_bus_synchronization_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-COM-CONTROL-ENABLED')
    def _parse_nm_com_control_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-PDU-RX-INDICATION-ENABLED')
    def _parse_nm_pdu_rx_indication_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-REMOTE-SLEEP-IND-ENABLED')
    def _parse_nm_remote_sleep_ind_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-STATE-CHANGE-IND-ENABLED')
    def _parse_nm_state_change_ind_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-USER-DATA-ENABLED')
    def _parse_nm_user_data_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-REPEAT-MSG-IND-ENABLED')
    def _parse_nm_repeat_msg_ind_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-NODE-DETECTION-ENABLED')
    def _parse_nm_node_detection_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('NM-NODE-ID-ENABLED')
    def _parse_nm_node_id_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)
