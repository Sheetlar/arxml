from xml.etree.ElementTree import Element

from autosar.model.enums import GlobalTimeCrcValidationEnum, GlobalTimeIcvVerificationEnum
from autosar.model.global_time import (
    GlobalTimeCanSlave,
    GlobalTimeEthSlave,
    GlobalTimeFrSlave,
    UserDefinedGlobalTimeSlave,
    GlobalTimeSlave,
)
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.parser_base import handler, ParserSelector


class GlobalTimeSlaveParser(IdentifiableParser[GlobalTimeSlave]):
    @handler('COMMUNICATION-CONNECTOR-REF')
    def _parse_communication_connector_ref(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('ICV-VERIFICATION')
    def _parse_icv_verification(self, xml_element: Element) -> GlobalTimeIcvVerificationEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeIcvVerificationEnum)

    @handler('FOLLOW-UP-TIMEOUT-VALUE')
    def _parse_follow_up_timeout_value(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('TIME-LEAP-FUTURE-THRESHOLD')
    def _parse_time_leap_future_threshold(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('TIME-LEAP-PAST-THRESHOLD')
    def _parse_time_leap_past_threshold(self, xml_element: Element) -> float | None:
        return self._parse_float_node(xml_element)

    @handler('TIME-LEAP-HEALING-COUNTER')
    def _parse_time_leap_healing_counter(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class GlobalTimeCanSlaveParser(GlobalTimeSlaveParser[GlobalTimeCanSlave]):
    _returned_type = GlobalTimeCanSlave

    @handler('CRC-VALIDATED')
    def _parse_crc_validated(self, xml_element: Element) -> GlobalTimeCrcValidationEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeCrcValidationEnum)

    @handler('SEQUENCE-COUNTER-JUMP-WIDTH')
    def _parse_sequence_counter_jump_width(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class GlobalTimeEthSlaveParser(GlobalTimeSlaveParser[GlobalTimeEthSlave]):
    _returned_type = GlobalTimeEthSlave

    @handler('CRC-VALIDATED')
    def _parse_crc_validated(self, xml_element: Element) -> GlobalTimeCrcValidationEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeCrcValidationEnum)


class GlobalTimeFrSlaveParser(GlobalTimeSlaveParser[GlobalTimeFrSlave]):
    _returned_type = GlobalTimeFrSlave

    @handler('CRC-VALIDATED')
    def _parse_crc_validated(self, xml_element: Element) -> GlobalTimeCrcValidationEnum | None:
        return self._parse_enum_node(xml_element, GlobalTimeCrcValidationEnum)

    @handler('SEQUENCE-COUNTER-JUMP-WIDTH')
    def _parse_sequence_counter_jump_width(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class UserDefinedGlobalTimeSlaveParser(GlobalTimeSlaveParser[UserDefinedGlobalTimeSlave]):
    _returned_type = UserDefinedGlobalTimeSlave


class GlobalTimeSlaveParserSelector(ParserSelector[GlobalTimeSlave]):
    _tag_map = {
        'GLOBAL-TIME-CAN-SLAVE': GlobalTimeCanSlaveParser,
        'GLOBAL-TIME-ETH-SLAVE': GlobalTimeEthSlaveParser,
        'GLOBAL-TIME-FR-SLAVE': GlobalTimeFrSlaveParser,
        'USER-DEFINED-GLOBAL-TIME-SLAVE': UserDefinedGlobalTimeSlaveParser,
    }
