from xml.etree.ElementTree import Element

from autosar.model.communication.e2e_wrapper import (
    EndToEndDescription,
    EndToEndProtectionISignalIPdu,
    EndToEndProtectionVariablePrototype,
    EndToEndProtection,
    EndToEndProtectionSet,
)
from autosar.model.instance_ref import VariableDataPrototypeInSystemInstanceRef
from autosar.parser.identifiable import IdentifiableParser
from autosar.parser.instance_ref_parser import VariableDataPrototypeInSystemInstRefParser
from autosar.parser.parser_base import (
    handler,
    multiple_with_check,
    eval_children,
    BasicParser,
)


class EndToEndDescriptionParser(BasicParser[EndToEndDescription]):
    _returned_type = EndToEndDescription

    @handler('CATEGORY')
    def _parse_category(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('DATA-IDS')
    @eval_children
    @multiple_with_check
    def _parse_data_id(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('DATA-ID-MODE')
    def _parse_data_id_mode(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('DATA-LENGTH')
    def _parse_data_length(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('MAX-DELTA-COUNTER-INIT')
    def _parse_max_delta_counter_init(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('CRC-OFFSET')
    def _parse_crc_offset(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('COUNTER-OFFSET')
    def _parse_counter_offset(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('MAX-NO-NEW-OR-REPEATED-DATA')
    def _parse_max_no_new_or_repeated_data(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('SYNC-COUNTER-INIT')
    def _parse_sync_counter_init(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)

    @handler('DATA-ID-NIBBLE-OFFSET')
    def _parse_data_id_nibble_offset(self, xml_element: Element) -> int | None:
        return self._parse_int_node(xml_element)


class EndToEndProtectionISignalIPduParser(BasicParser[EndToEndProtectionISignalIPdu]):
    _returned_type = EndToEndProtectionISignalIPdu

    @handler('I-SIGNAL-I-PDU-REF', required=True)
    def _parse_i_signal_i_pdu(self, xml_element: Element) -> str:
        if (ref := self._parse_text_node(xml_element)) is None:
            raise ValueError
        return ref

    @handler('I-SIGNAL-GROUP-REF', required=True)
    def _parse_i_signal_group(self, xml_element: Element) -> str:
        if (ref := self._parse_text_node(xml_element)) is None:
            raise ValueError
        return ref

    @handler('DATA-OFFSET', required=True)
    def _parse_data_offset(self, xml_element: Element) -> int:
        if (off := self._parse_int_node(xml_element)) is None:
            raise ValueError
        return off


class EndToEndProtectionVariablePrototypeParser(BasicParser[EndToEndProtectionVariablePrototype]):
    _returned_type = EndToEndProtectionVariablePrototype

    @handler('SHORT-LABEL')
    def _parse_short_label(self, xml_element: Element) -> str | None:
        return self._parse_text_node(xml_element)

    @handler('RECEIVER')
    def _parse_receiver(self, xml_element: Element) -> VariableDataPrototypeInSystemInstanceRef | None:
        parser = VariableDataPrototypeInSystemInstRefParser()
        return parser.parse_element(xml_element)

    @handler('SENDER')
    def _parse_sender(self, xml_element: Element) -> VariableDataPrototypeInSystemInstanceRef | None:
        parser = VariableDataPrototypeInSystemInstRefParser()
        return parser.parse_element(xml_element)


class EndToEndProtectionParser(IdentifiableParser[EndToEndProtection]):
    _returned_type = EndToEndProtection

    @handler('END-TO-END-PROFILE', param='profile')
    def _parse_profile(self, xml_element: Element) -> EndToEndDescription | None:
        parser = EndToEndDescriptionParser()
        return parser.parse_element(xml_element)

    @handler('END-TO-END-PROTECTION-I-SIGNAL-I-PDUS', param='i_signal_i_pdus')
    @multiple_with_check
    def _parse_i_signal_i_pdu(self, xml_element: Element) -> EndToEndProtectionISignalIPdu | None:
        parser = EndToEndProtectionISignalIPduParser()
        return parser.parse_element(xml_element)

    @handler('END-TO-END-PROTECTION-VARIABLE-PROTOTYPES', param='variable_prototypes')
    @multiple_with_check
    def _parse_variable_prototype(self, xml_element: Element) -> EndToEndProtectionVariablePrototype | None:
        parser = EndToEndProtectionVariablePrototypeParser()
        return parser.parse_element(xml_element)


class EndToEndProtectionSetParser(IdentifiableParser[EndToEndProtectionSet]):
    _returned_type = EndToEndProtectionSet

    @handler('END-TO-END-PROTECTIONS')
    @multiple_with_check
    def _parse_end_to_end_protection(self, xml_element: Element) -> EndToEndProtection | None:
        parser = EndToEndProtectionParser()
        return parser.parse_element(xml_element)
