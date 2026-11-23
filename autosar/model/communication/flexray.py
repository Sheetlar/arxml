from dataclasses import dataclass, field

from autosar.model.communication.frame import Frame
from autosar.model.communication.nm import BusspecificNmEcu, NmNode, NmCluster, NmClusterCoupling
from autosar.model.enums import FlexrayNmScheduleVariant


class FlexrayFrame(Frame):
    pass


@dataclass(repr=False)
class FlexrayNmEcu(BusspecificNmEcu):
    nm_hw_vote_enabled: bool | None = None
    nm_main_function_across_fr_cycle: bool | None = None


class FlexrayNmNode(NmNode):
    pass


class FlexrayNmCluster(NmCluster[FlexrayNmNode]):
    def __init__(
            self,
            nm_data_cycle: int | None = None,
            nm_repetition_cycle: int | None = None,
            nm_voting_cycle: int | None = None,
            nm_remote_sleep_indication_time: float | None = None,
            nm_repeat_message_time: float | None = None,
            nm_main_function_period: float | None = None,
            nm_car_wake_up_bit_position: int | None = None,
            nm_car_wake_up_filter_node_id: int | None = None,
            nm_car_wake_up_filter_enabled: bool | None = None,
            nm_car_wake_up_rx_enabled: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.nm_data_cycle = nm_data_cycle
        self.nm_repetition_cycle = nm_repetition_cycle
        self.nm_voting_cycle = nm_voting_cycle
        self.nm_remote_sleep_indication_time = nm_remote_sleep_indication_time
        self.nm_repeat_message_time = nm_repeat_message_time
        self.nm_main_function_period = nm_main_function_period
        self.nm_car_wake_up_bit_position = nm_car_wake_up_bit_position
        self.nm_car_wake_up_filter_node_id = nm_car_wake_up_filter_node_id
        self.nm_car_wake_up_filter_enabled = nm_car_wake_up_filter_enabled
        self.nm_car_wake_up_rx_enabled = nm_car_wake_up_rx_enabled


@dataclass(repr=False)
class FlexrayNmClusterCoupling(NmClusterCoupling):
    nm_schedule_variant: FlexrayNmScheduleVariant
    coupled_cluster_refs: list[str] = field(default_factory=list)
