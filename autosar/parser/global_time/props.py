from xml.etree.ElementTree import Element

from autosar.model.enums import GlobalTimePortRoleEnum, EthGlobalTimeMessageFormatEnum
from autosar.model.global_time import (
    GlobalTimeCorrectionProps,
    EthTSynCrcFlags,
    EthGlobalTimeManagedCouplingPort,
    CanGlobalTimeDomainProps,
    EthGlobalTimeDomainProps,
    FrGlobalTimeDomainProps,
    GlobalTimeDomainProps,
)
from autosar.parser.parser_base import (
    handler,
    multiple_with_check,
    eval_children,
    BasicParser,
    ParserSelector,
)


class GlobalTimeCorrectionPropsParser(BasicParser[GlobalTimeCorrectionProps]):
    _returned_type = GlobalTimeCorrectionProps

    @handler('ALLOW-PROVIDER-RATE-CORRECTION')
    def _parse_allow_provider_rate_correction(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('OFFSET-CORRECTION-ADAPTION-INTERVAL')
    def _parse_offset_correction_adaption_interval(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('OFFSET-CORRECTION-JUMP-THRESHOLD')
    def _parse_offset_correction_jump_threshold(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('RATE-DEVIATION-MEASUREMENT-DURATION')
    def _parse_rate_deviation_measurement_duration(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('RATE-CORRECTION-MEASUREMENT-DURATION')
    def _parse_rate_correction_measurement_duration(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('RATE-CORRECTIONS-PER-MEASUREMENT-DURATION')
    def _parse_rate_corrections_per_measurement_duration(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('RATE-CORRECTION-THRESHOLD')
    def _parse_rate_correction_threshold(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('PROVIDER-RATE-DEVIATION-MAX')
    def _parse_provider_rate_deviation_max(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class EthTSynCrcFlagsParser(BasicParser[EthTSynCrcFlags]):
    _returned_type = EthTSynCrcFlags

    @handler('CRC-CORRECTION-FIELD')
    def _parse_crc_correction_field(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('CRC-DOMAIN-NUMBER')
    def _parse_crc_domain_number(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('CRC-MESSAGE-LENGTH')
    def _parse_crc_message_length(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('CRC-PRECISE-ORIGIN-TIMESTAMP')
    def _parse_crc_precise_origin_timestamp(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('CRC-SEQUENCE-ID')
    def _parse_crc_sequence_id(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('CRC-SOURCE-PORT-IDENTITY')
    def _parse_crc_source_port_identity(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class EthGlobalTimeManagedCouplingPortParser(BasicParser[EthGlobalTimeManagedCouplingPort]):
    _returned_type = EthGlobalTimeManagedCouplingPort

    @handler('COUPLING-PORT-REF')
    def _parse_coupling_port_ref(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('GLOBAL-TIME-PORT-ROLE')
    def _parse_global_time_port_role(self, xml_element: Element) -> GlobalTimePortRoleEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimePortRoleEnum)

    @handler('GLOBAL-TIME-TX-PERIOD')
    def _parse_global_time_tx_period(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('PDELAY-LATENCY-THRESHOLD')
    def _parse_pdelay_latency_threshold(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('PDELAY-REQUEST-PERIOD')
    def _parse_pdelay_request_period(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('PDELAY-RESP-AND-RESP-FOLLOW-UP-TIMEOUT')
    def _parse_pdelay_resp_and_resp_follow_up_timeout(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('PDELAY-RESPONSE-ENABLED')
    def _parse_pdelay_response_enabled(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class CanGlobalTimeDomainPropsParser(BasicParser[CanGlobalTimeDomainProps]):
    _returned_type = CanGlobalTimeDomainProps

    @handler('FUP-DATA-ID-LISTS', param='fup_data_id_list')
    @eval_children
    @multiple_with_check
    def _parse_fup_data_id_list(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('SYNC-DATA-ID-LISTS', param='sync_data_id_list')
    @eval_children
    @multiple_with_check
    def _parse_sync_data_id_list(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class EthGlobalTimeDomainPropsParser(BasicParser[EthGlobalTimeDomainProps]):
    _returned_type = EthGlobalTimeDomainProps

    @handler('MESSAGE-COMPLIANCE', required=True)
    def _parse_message_compliance(self, xml_element: Element) -> EthGlobalTimeMessageFormatEnum:
        if (mf := self._parse_enum_node(xml_element, EthGlobalTimeMessageFormatEnum)) is None:
            raise ValueError
        return mf

    @handler('DESTINATION-PHYSICAL-ADDRESS')
    def _parse_destination_physical_address(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('VLAN-PRIORITY')
    def _parse_vlan_priority(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('FUP-DATA-ID-LISTS', param='fup_data_id_list')
    @eval_children
    @multiple_with_check
    def _parse_fup_data_id_list(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('CRC-FLAGS')
    def _parse_crc_flags(self, xml_element: Element) -> EthTSynCrcFlags | None:
        parser = EthTSynCrcFlagsParser()
        return parser.parse_element(xml_element)

    @handler('MANAGED-COUPLING-PORTS')
    @eval_children
    @multiple_with_check(expected_name='ETH-GLOBAL-TIME-MANAGED-COUPLING-PORT')
    def _parse_managed_coupling_ports(self, xml_element: Element) -> EthGlobalTimeManagedCouplingPort | None:
        parser = EthGlobalTimeManagedCouplingPortParser()
        return parser.parse_element(xml_element)


class FrGlobalTimeDomainPropsParser(BasicParser[FrGlobalTimeDomainProps]):
    _returned_type = FrGlobalTimeDomainProps

    @handler('SYNC-DATA-ID-LISTS', param='sync_data_id_list')
    @eval_children
    @multiple_with_check
    def _parse_sync_data_id_list(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class GlobalTimeDomainPropsParserSelector(ParserSelector[GlobalTimeDomainProps]):
    _tag_map = {
        'CAN-GLOBAL-TIME-DOMAIN-PROPS': CanGlobalTimeDomainPropsParser,
        'ETH-GLOBAL-TIME-DOMAIN-PROPS': EthGlobalTimeDomainPropsParser,
        'FR-GLOBAL-TIME-DOMAIN-PROPS': FrGlobalTimeDomainPropsParser,
    }
