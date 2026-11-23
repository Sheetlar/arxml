from dataclasses import dataclass, field
from typing import Iterable

from autosar.misc import filter_none
from autosar.model.ar_object import ArObject
from autosar.model.base import Identifiable
from autosar.model.communication.frame import Frame, FrameTriggering
from autosar.model.enums import (
    CanAddressingModeType,
    CanFrameRxBehaviorEnum,
    CanFrameTxBehaviorEnum,
    CanTpAddressingFormatType,
    NetworkTargetAddressType,
    CanTpChannelModeType,
)
from autosar.model.communication.nm import BusspecificNmEcu, NmNode, NmCluster, NmClusterCoupling
from autosar.model.communication.tp import TpConnection, TpConfig


@dataclass
class RxIdentifierRange(ArObject):
    lower_can_id: int
    upper_can_id: int


class CanFrame(Frame):
    pass


class CanFrameTriggering(FrameTriggering):
    def __init__(
            self,
            can_addressing_mode: CanAddressingModeType,
            can_frame_rx_behavior: CanFrameRxBehaviorEnum,
            can_frame_tx_behavior: CanFrameTxBehaviorEnum,
            identifier: int | None = None,
            rx_mask: int | None = None,
            tx_mask: int | None = None,
            j1939_requestable: bool = False,
            rx_identifier_range: RxIdentifierRange | None = None,
            can_xl_frame_triggering_props: None = None,
            absolutely_scheduled_timing: None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.can_addressing_mode = can_addressing_mode
        self.identifier = identifier
        self.can_frame_rx_behavior = can_frame_rx_behavior
        self.can_frame_tx_behavior = can_frame_tx_behavior
        self.rx_mask = rx_mask
        self.tx_mask = tx_mask
        self.j1939_requestable = j1939_requestable
        self.rx_identifier_range = rx_identifier_range
        self.can_xl_frame_triggering_props = can_xl_frame_triggering_props
        self.absolutely_scheduled_timing = absolutely_scheduled_timing


class CanTpAddress(Identifiable):
    def __init__(
            self,
            tp_address: int,
            tp_address_extension_value: int | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.tp_address = tp_address
        self.tp_address_extension_value = tp_address_extension_value


class CanTpChannel(Identifiable):
    def __init__(
            self,
            channel_id: int | None = None,
            channel_mode: CanTpChannelModeType | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.channel_id = channel_id
        self.channel_mode = channel_mode


class CanTpConnection(TpConnection):
    def __init__(
            self,
            addressing_format: CanTpAddressingFormatType,
            can_tp_channel_ref: str,
            data_pdu_ref: str,
            padding_activation: bool,
            tp_sdu_ref: str,
            cancellation: bool | None = None,
            flow_control_pdu_ref: str | None = None,
            max_block_size: int | None = None,
            multicast_ref: str | None = None,
            receiver_refs: Iterable[str] | None = None,
            ta_type: NetworkTargetAddressType | None = None,
            timeout_br: float | None = None,
            timeout_bs: float | None = None,
            timeout_cr: float | None = None,
            timeout_cs: float | None = None,
            transmitter_ref: str | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.addressing_format = addressing_format
        self.can_tp_channel_ref = can_tp_channel_ref
        self.data_pdu_ref = data_pdu_ref
        self.padding_activation = padding_activation
        self.tp_sdu_ref = tp_sdu_ref
        self.cancellation = cancellation
        self.flow_control_pdu_ref = flow_control_pdu_ref
        self.max_block_size = max_block_size
        self.multicast_ref = multicast_ref
        self.receiver_refs = self.eval_children(receiver_refs)
        self.ta_type = ta_type
        self.timeout_br = timeout_br
        self.timeout_bs = timeout_bs
        self.timeout_cr = timeout_cr
        self.timeout_cs = timeout_cs
        self.transmitter_ref = transmitter_ref


@dataclass(repr=False)
class CanTpEcu(ArObject):
    ecu_instance_ref: str
    cycle_time_main_function: float | None = None


class CanTpNode(Identifiable):
    def __init__(
            self,
            connector_ref: str | None = None,
            tp_address_ref: str | None = None,
            max_fc_wait: int | None = None,
            st_min: float | None = None,
            timeout_ar: float | None = None,
            timeout_as: float | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.connector_ref = connector_ref
        self.tp_address_ref = tp_address_ref
        self.max_fc_wait = max_fc_wait
        self.st_min = st_min
        self.timeout_ar = timeout_ar
        self.timeout_as = timeout_as


class CanTpConfig(TpConfig):
    def __init__(
            self,
            tp_addresses: Iterable[CanTpAddress] | None = None,
            tp_channels: Iterable[CanTpChannel] | None = None,
            tp_connections: Iterable[CanTpConnection] | None = None,
            tp_ecus: Iterable[CanTpEcu] | None = None,
            tp_nodes: Iterable[CanTpNode] | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.tp_addresses = self._set_parent(tp_addresses)
        self.tp_channels = self._set_parent(tp_channels)
        self.tp_connections = self._set_parent(tp_connections)
        self.tp_ecus = self.eval_children(tp_ecus)
        self.tp_nodes = self._set_parent(tp_nodes)

    @property
    def _findable_children(self) -> Iterable[ArObject]:
        yield from self.tp_addresses
        yield from self.tp_channels
        yield from filter_none(c.ident for c in self.tp_connections)
        yield from self.tp_nodes


@dataclass(repr=False)
class CanNmEcu(BusspecificNmEcu):
    pass


class CanNmNode(NmNode):
    def __init__(
            self,
            all_nm_messages_keep_awake: bool | None = None,
            nm_car_wake_up_filter_enabled: bool | None = None,
            nm_car_wake_up_rx_enabled: bool | None = None,
            nm_msg_cycle_offset: float | None = None,
            nm_msg_reduced_time: float | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.all_nm_messages_keep_awake = all_nm_messages_keep_awake
        self.nm_car_wake_up_filter_enabled = nm_car_wake_up_filter_enabled
        self.nm_car_wake_up_rx_enabled = nm_car_wake_up_rx_enabled
        self.nm_msg_cycle_offset = nm_msg_cycle_offset
        self.nm_msg_reduced_time = nm_msg_reduced_time

    @property
    def tx_nm_pdu_ref(self) -> str | None:
        if len(self.tx_nm_pdu_refs) == 0:
            return None
        return self.tx_nm_pdu_refs[0]


class CanNmCluster(NmCluster[CanNmNode]):
    def __init__(
            self,
            nm_busload_reduction_active: bool | None = None,
            nm_immediate_nm_transmissions: int | None = None,
            nm_message_timeout_time: float | None = None,
            nm_msg_cycle_time: float | None = None,
            nm_network_timeout: float | None = None,
            nm_remote_sleep_indication_time: float | None = None,
            nm_repeat_message_time: float | None = None,
            nm_wait_bus_sleep_time: float | None = None,
            nm_car_wake_up_bit_position: int | None = None,
            nm_car_wake_up_filter_node_id: int | None = None,
            nm_cbv_position: int | None = None,
            nm_nid_position: int | None = None,
            nm_immediate_nm_cycle_time: float | None = None,
            nm_pn_handle_multiple_network_requests: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.nm_busload_reduction_active = nm_busload_reduction_active
        self.nm_immediate_nm_transmissions = nm_immediate_nm_transmissions
        self.nm_message_timeout_time = nm_message_timeout_time
        self.nm_msg_cycle_time = nm_msg_cycle_time
        self.nm_network_timeout = nm_network_timeout
        self.nm_remote_sleep_indication_time = nm_remote_sleep_indication_time
        self.nm_repeat_message_time = nm_repeat_message_time
        self.nm_wait_bus_sleep_time = nm_wait_bus_sleep_time
        self.nm_car_wake_up_bit_position = nm_car_wake_up_bit_position
        self.nm_car_wake_up_filter_node_id = nm_car_wake_up_filter_node_id
        self.nm_cbv_position = nm_cbv_position
        self.nm_nid_position = nm_nid_position
        self.nm_immediate_nm_cycle_time = nm_immediate_nm_cycle_time
        self.nm_pn_handle_multiple_network_requests = nm_pn_handle_multiple_network_requests


@dataclass(repr=False)
class CanNmClusterCoupling(NmClusterCoupling):
    nm_busload_reduction_enabled: bool
    nm_immediate_restart_enabled: bool
    coupled_cluster_refs: list[str] = field(default_factory=list)
