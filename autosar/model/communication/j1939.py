from dataclasses import dataclass

from autosar.model.ar_object import ArObject
from autosar.model.communication.nm import BusspecificNmEcu, NmNode, NmCluster
from autosar.model.enums import J1939NmAddressConfigurationCapabilityEnum


@dataclass(repr=False)
class J1939NodeName(ArObject):
    arbitrary_address_capable: bool
    ecu_instance: int
    function: int
    function_instance: int
    identity_number: int
    industry_group: int
    manufacturer_code: int
    vehicle_system: int
    vehicle_system_instance: int


@dataclass(repr=False)
class J1939NmEcu(BusspecificNmEcu):
    pass


class J1939NmNode(NmNode):
    def __init__(
            self,
            address_configuration_capability: J1939NmAddressConfigurationCapabilityEnum | None = None,
            j1939_node_ref: str | None = None,
            node_name: J1939NodeName | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.address_configuration_capability = address_configuration_capability
        self.j1939_node_ref = j1939_node_ref
        self.node_name = node_name

    @property
    def tx_nm_pdu_ref(self) -> str | None:
        if len(self.tx_nm_pdu_refs) == 0:
            return None
        return self.tx_nm_pdu_refs[0]


class J1939NmCluster(NmCluster[J1939NmNode]):
    def __init__(
            self,
            address_claim_enabled: bool | None = None,
            uses_dynamic_addressing: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.address_claim_enabled = address_claim_enabled
        self.uses_dynamic_addressing = uses_dynamic_addressing
