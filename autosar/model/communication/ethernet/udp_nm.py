from dataclasses import dataclass, field

from autosar.model.communication.nm import BusspecificNmEcu, NmNode, NmCluster, NmClusterCoupling


@dataclass(repr=False)
class UdpNmEcu(BusspecificNmEcu):
    pass


class UdpNmNode(NmNode):
    def __init__(
            self,
            nm_msg_cycle_offset: float,
            all_nm_messages_keep_awake: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.nm_msg_cycle_offset = nm_msg_cycle_offset
        self.all_nm_messages_keep_awake = all_nm_messages_keep_awake

    @property
    def tx_nm_pdu_ref(self) -> str | None:
        if len(self.tx_nm_pdu_refs) == 0:
            return None
        return self.tx_nm_pdu_refs[0]


class UdpNmCluster(NmCluster[UdpNmNode]):
    def __init__(
            self,
            nm_msg_cycle_time: float | None = None,
            nm_network_timeout: float | None = None,
            nm_remote_sleep_indication_time: float | None = None,
            nm_repeat_message_time: float | None = None,
            nm_wait_bus_sleep_time: float | None = None,
            nm_cbv_position: int | None = None,
            nm_nid_position: int | None = None,
            nm_immediate_nm_transmissions: int | None = None,
            nm_immediate_nm_cycle_time: float | None = None,
            nm_message_timeout_time: float | None = None,
            nm_pn_handle_multiple_network_requests: bool | None = None,
            vlan_ref: str | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.nm_msg_cycle_time = nm_msg_cycle_time
        self.nm_network_timeout = nm_network_timeout
        self.nm_remote_sleep_indication_time = nm_remote_sleep_indication_time
        self.nm_repeat_message_time = nm_repeat_message_time
        self.nm_wait_bus_sleep_time = nm_wait_bus_sleep_time
        self.nm_cbv_position = nm_cbv_position
        self.nm_nid_position = nm_nid_position
        self.nm_immediate_nm_transmissions = nm_immediate_nm_transmissions
        self.nm_immediate_nm_cycle_time = nm_immediate_nm_cycle_time
        self.nm_message_timeout_time = nm_message_timeout_time
        self.nm_pn_handle_multiple_network_requests = nm_pn_handle_multiple_network_requests
        self.vlan_ref = vlan_ref


@dataclass(repr=False)
class UdpNmClusterCoupling(NmClusterCoupling):
    nm_immediate_restart_enabled: bool | None = None
    coupled_cluster_refs: list[str] = field(default_factory=list)
