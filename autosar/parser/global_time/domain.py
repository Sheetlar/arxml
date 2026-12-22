from xml.etree.ElementTree import Element

from autosar.model.global_time import (
    GlobalTimeCorrectionProps,
    NetworkSegmentIdentification,
    GlobalTimeGateway,
    GlobalTimeDomainProps,
    GlobalTimeMaster,
    GlobalTimeSlave,
    GlobalTimeDomain,
)
from autosar.parser.global_time.master import GlobalTimeMasterParserSelector
from autosar.parser.global_time.props import (
    GlobalTimeCorrectionPropsParser,
    GlobalTimeDomainPropsParserSelector,
)
from autosar.parser.global_time.slave import GlobalTimeSlaveParserSelector
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import (
    handler,
    multiple_with_check,
    multiple,
    single_subclass_aggr,
    ref_variation,
    BasicParser,
)


class NetworkSegmentIdentificationParser(BasicParser[NetworkSegmentIdentification]):
    _returned_type = NetworkSegmentIdentification

    @handler('NETWORK-SEGMENT-ID')
    def _parse_network_segment_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class GlobalTimeGatewayParser(IdentifiableParser[GlobalTimeGateway]):
    _returned_type = GlobalTimeGateway

    @handler('MASTER-REF', required=True)
    def _parse_master(self, xml_element: Element) -> str:
        if (ref := self._parse_text_node(xml_element)) is None:
            raise ValueError
        return ref

    @handler('SLAVE-REF', required=True)
    def _parse_slave(self, xml_element: Element) -> str:
        if (ref := self._parse_text_node(xml_element)) is None:
            raise ValueError
        return ref

    @handler('HOST-REF')
    def _parse_host(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)


class GlobalTimeDomainParser(IdentifiableParser[GlobalTimeDomain]):
    _returned_type = GlobalTimeDomain

    @handler('DOMAIN-ID')
    def _parse_domain_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('ICV-FRESHNESS-VALUE-ID')
    def _parse_icv_freshness_value_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('DEBOUNCE-TIME')
    def _parse_debounce_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('SYNC-LOSS-TIMEOUT')
    def _parse_sync_loss_timeout(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('MAX-PROGRESSION-MISMATCH-THRESHOLD')
    def _parse_max_progression_mismatch_threshold(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('GATEWAYS')
    @multiple_with_check(expected_name='GLOBAL-TIME-GATEWAY')
    def _parse_gateway(self, xml_element: Element) -> GlobalTimeGateway | None:
        parser = GlobalTimeGatewayParser()
        return parser.parse_element(xml_element)

    @handler('GLOBAL-TIME-CORRECTION-PROPS')
    def _parse_global_time_correction_props(self, xml_element: Element) -> GlobalTimeCorrectionProps | None:
        parser = GlobalTimeCorrectionPropsParser()
        return parser.parse_element(xml_element)

    @handler('NETWORK-SEGMENT-ID')
    def _parse_network_segment_id(self, xml_element: Element) -> NetworkSegmentIdentification | None:
        parser = NetworkSegmentIdentificationParser()
        return parser.parse_element(xml_element)

    @handler('GLOBAL-TIME-DOMAIN-PROPERTYS', 'GLOBAL-TIME-DOMAIN-PROPS', param='global_time_domain_properties')
    @multiple
    def _parse_global_time_domain_property(self, xml_element: Element) -> GlobalTimeDomainProps | None:
        parser = GlobalTimeDomainPropsParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('GLOBAL-TIME-MASTERS')
    @multiple
    def _parse_global_time_master(self, xml_element: Element) -> GlobalTimeMaster | None:
        parser = GlobalTimeMasterParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('SLAVES')
    @multiple
    def _parse_slave(self, xml_element: Element) -> GlobalTimeSlave | None:
        parser = GlobalTimeSlaveParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('GLOBAL-TIME-SUB-DOMAINS', param='global_time_sub_domain_refs')
    @ref_variation
    def _parse_global_time_sub_domain(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('ICV-SECURE-COM-PROPSS', param='icv_secure_com_props_refs')
    @ref_variation
    def _parse_icv_secure_com_props(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('PDU-TRIGGERINGS', param='pdu_triggering_refs')
    @ref_variation
    def _parse_pdu_triggering(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('MASTER')
    @single_subclass_aggr
    def _parse_master(self, xml_element: Element) -> GlobalTimeMaster | None:
        parser = GlobalTimeMasterParserSelector(xml_element.tag)
        return parser.parse_element(xml_element)

    @handler('SUB-DOMAIN-REFS')
    @multiple_with_check
    def _parse_sub_domain(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)
