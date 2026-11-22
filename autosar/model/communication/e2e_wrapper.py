from dataclasses import dataclass, field
from typing import Iterable

from autosar.model.ar_object import ArObject
from autosar.model.base import Identifiable
from autosar.model.element import Element
from autosar.model.instance_ref import VariableDataPrototypeInSystemInstanceRef


@dataclass(repr=False)
class EndToEndDescription(ArObject):
    category: str | None = None
    data_ids: list[int] = field(default_factory=list)
    data_id_mode: int | None = None
    data_length: int | None = None
    max_delta_counter_init: int | None = None
    crc_offset: int | None = None
    counter_offset: int | None = None
    max_no_new_or_repeated_data: int | None = None
    sync_counter_init: int | None = None
    data_id_nibble_offset: int | None = None


@dataclass(repr=False)
class EndToEndProtectionISignalIPdu(ArObject):
    i_signal_i_pdu_ref: str
    i_signal_group_ref: str
    data_offset: int


@dataclass(repr=False)
class EndToEndProtectionVariablePrototype(ArObject):
    short_label: str | None = None
    receiver: VariableDataPrototypeInSystemInstanceRef | None = None
    sender: VariableDataPrototypeInSystemInstanceRef | None = None


class EndToEndProtection(Identifiable):
    def __init__(
            self,
            profile: EndToEndDescription | None = None,
            i_signal_i_pdus: Iterable[EndToEndProtectionISignalIPdu] | None = None,
            variable_prototypes: Iterable[EndToEndProtectionVariablePrototype] | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.end_to_end_profile = profile
        self.end_to_end_protection_i_signal_i_pdus = self.eval_children(i_signal_i_pdus)
        self.end_to_end_protection_variable_prototypes = self.eval_children(variable_prototypes)


class EndToEndProtectionSet(Element):
    def __init__(
            self,
            end_to_end_protections: Iterable[EndToEndProtection] | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.end_to_end_protections = self._set_parent(end_to_end_protections)
