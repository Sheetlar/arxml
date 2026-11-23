from xml.etree.ElementTree import Element

from autosar.model.communication.can import CanNmClusterCoupling
from autosar.model.communication.ethernet.udp_nm import UdpNmClusterCoupling
from autosar.model.communication.flexray import FlexrayNmClusterCoupling
from autosar.model.communication.nm import AnyNmCluster, AnyNmClusterCoupling, NmEcu, NmConfig
from autosar.model.enums import FlexrayNmScheduleVariant
from autosar.parser.communication.nm.cluster import NmClusterParserSelector
from autosar.parser.communication.nm.ecu import NmEcuParser
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import (
    handler,
    multiple_with_check,
    multiple,
    eval_children,
    BasicParser,
    ParserSelector,
)


class CanNmClusterCouplingParser(BasicParser[CanNmClusterCoupling]):
    _returned_type = CanNmClusterCoupling

    @handler('NM-BUSLOAD-REDUCTION-ENABLED', required=True)
    def _parse_nm_busload_reduction_enabled(self, xml_element: Element) -> bool:
        if (br := self._parse_boolean_node(xml_element)) is None:
            raise ValueError
        return br

    @handler('NM-IMMEDIATE-RESTART-ENABLED', required=True)
    def _parse_nm_immediate_restart_enabled(self, xml_element: Element) -> bool:
        if (ir := self._parse_boolean_node(xml_element)) is None:
            raise ValueError
        return ir

    @handler('COUPLED-CLUSTER-REFS')
    @eval_children
    @multiple_with_check
    def _parse_coupled_cluster(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class FlexrayNmClusterCouplingParser(BasicParser[FlexrayNmClusterCoupling]):
    _returned_type = FlexrayNmClusterCoupling

    @handler('NM-SCHEDULE-VARIANT', required=True)
    def _parse_nm_schedule_variant(self, xml_element: Element) -> FlexrayNmScheduleVariant:
        if (var := self._parse_enum_node(xml_element, FlexrayNmScheduleVariant)) is None:
            raise ValueError
        return var

    @handler('COUPLED-CLUSTER-REFS')
    @eval_children
    @multiple_with_check
    def _parse_coupled_cluster(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class UdpNmClusterCouplingParser(BasicParser[UdpNmClusterCoupling]):
    _returned_type = UdpNmClusterCoupling

    @handler('NM-IMMEDIATE-RESTART-ENABLED')
    def _parse_nm_immediate_restart_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('COUPLED-CLUSTER-REFS')
    @eval_children
    @multiple_with_check
    def _parse_coupled_cluster(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class NmClusterCouplingParserSelector(ParserSelector[AnyNmClusterCoupling]):
    _tag_map = {
        'CAN-NM-CLUSTER-COUPLING': CanNmClusterCouplingParser,
        'FLEXRAY-NM-CLUSTER-COUPLING': FlexrayNmClusterCouplingParser,
        'UDP-NM-CLUSTER-COUPLING': UdpNmClusterCouplingParser,
    }


class NmConfigParser(IdentifiableParser[NmConfig]):
    _returned_type = NmConfig

    @handler('NM-CLUSTERS')
    @multiple
    def _parse_nm_cluster(self, xml_element: Element) -> AnyNmCluster | None:
        parser = NmClusterParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('NM-CLUSTER-COUPLINGS')
    @multiple
    def _parse_nm_cluster_coupling(self, xml_element: Element) -> AnyNmClusterCoupling | None:
        parser = NmClusterCouplingParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('NM-IF-ECUS')
    @multiple_with_check(expected_name='NM-ECU')
    def _parse_nm_if_ecu(self, xml_element: Element) -> NmEcu | None:
        parser = NmEcuParser()
        return parser.parse_element(xml_element)
