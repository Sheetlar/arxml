from xml.etree.ElementTree import Element

from autosar.model.enums import GlobalTimeCrcSupportEnum, GlobalTimeIcvSupportEnum
from autosar.model.global_time import (
    EthTSynSubTlvConfig,
    GlobalTimeCanMaster,
    GlobalTimeEthMaster,
    GlobalTimeFrMaster,
    UserDefinedGlobalTimeMaster,
    GlobalTimeMaster,
)
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import handler, BasicParser, ParserSelector


class EthTSynSubTlvConfigParser(BasicParser[EthTSynSubTlvConfig]):
    _returned_type = EthTSynSubTlvConfig

    @handler('STATUS-SUB-TLV')
    def _parse_status_sub_tlv(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('TIME-SUB-TLV')
    def _parse_time_sub_tlv(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)

    @handler('USER-DATA-SUB-TLV')
    def _parse_user_data_sub_tlv(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class GlobalTimeMasterParser(IdentifiableParser[GlobalTimeMaster]):
    @handler('COMMUNICATION-CONNECTOR-REF')
    def _parse_communication_connector_ref(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('ICV-SECURED')
    def _parse_icv_secured(self, xml_element: Element) -> GlobalTimeIcvSupportEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeIcvSupportEnum)

    @handler('IMMEDIATE-RESUME-TIME')
    def _parse_immediate_resume_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('SYNC-PERIOD')
    def _parse_sync_period(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('IS-SYSTEM-WIDE-GLOBAL-TIME-MASTER')
    def _parse_is_system_wide_global_time_master(self, xml_element: Element) -> bool | None:
        return self._parse_boolean_node(xml_element)


class GlobalTimeCanMasterParser(GlobalTimeMasterParser[GlobalTimeCanMaster]):
    _returned_type = GlobalTimeCanMaster

    @handler('CRC-SECURED')
    def _parse_crc_secured(self, xml_element: Element) -> GlobalTimeCrcSupportEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeCrcSupportEnum)

    @handler('SYNC-CONFIRMATION-TIMEOUT')
    def _parse_sync_confirmation_timeout(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)


class GlobalTimeEthMasterParser(GlobalTimeMasterParser[GlobalTimeEthMaster]):
    _returned_type = GlobalTimeEthMaster

    @handler('CRC-SECURED')
    def _parse_crc_secured(self, xml_element: Element) -> GlobalTimeCrcSupportEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeCrcSupportEnum)

    @handler('HOLD-OVER-TIME')
    def _parse_hold_over_time(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('SUB-TLV-CONFIG')
    def _parse_sub_tlv_config(self, xml_element: Element) -> EthTSynSubTlvConfig | None:
        parser = EthTSynSubTlvConfigParser()
        return parser.parse_element(xml_element)


class GlobalTimeFrMasterParser(GlobalTimeMasterParser[GlobalTimeFrMaster]):
    _returned_type = GlobalTimeFrMaster

    @handler('CRC-SECURED')
    def _parse_crc_secured(self, xml_element: Element) -> GlobalTimeCrcSupportEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeCrcSupportEnum)


class UserDefinedGlobalTimeMasterParser(GlobalTimeMasterParser[UserDefinedGlobalTimeMaster]):
    _returned_type = UserDefinedGlobalTimeMaster


class GlobalTimeMasterParserSelector(ParserSelector[GlobalTimeMaster]):
    _tag_map = {
        'GLOBAL-TIME-CAN-MASTER': GlobalTimeCanMasterParser,
        'GLOBAL-TIME-ETH-MASTER': GlobalTimeEthMasterParser,
        'GLOBAL-TIME-FR-MASTER': GlobalTimeFrMasterParser,
        'USER-DEFINED-GLOBAL-TIME-MASTER': UserDefinedGlobalTimeMasterParser,
    }
