from dataclasses import dataclass, field
from typing import Iterable, TypeVar, Generic

from autosar.model.ar_object import ArObject
from autosar.model.base import Identifiable
from autosar.model.element import Element
from autosar.model.enums import NmCoordinatorRoleEnum, NmVariantEnum


@dataclass(repr=False)
class BusspecificNmEcu(ArObject):
    """Abstract"""


@dataclass(repr=False)
class NmCoordinator(ArObject):
    index: int | None = None
    nm_coord_sync_support: bool | None = None
    nm_global_coordinator_time: float | None = None
    nm_node_refs: list[str] = field(default_factory=list)


class NmNode(Identifiable):
    def __init__(
            self,
            controller_ref: str | None = None,
            nm_if_ecu_ref: str | None = None,
            rx_nm_pdu_refs: Iterable[str] | None = None,
            tx_nm_pdu_refs: Iterable[str] | None = None,
            nm_coord_cluster: int | None = None,
            nm_coordinator_role: NmCoordinatorRoleEnum | None = None,
            nm_node_id: int | None = None,
            nm_passive_mode_enabled: bool | None = None,
            nm_variant: NmVariantEnum | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.controller_ref = controller_ref
        self.nm_if_ecu_ref = nm_if_ecu_ref
        self.rx_nm_pdu_refs = self.eval_children(rx_nm_pdu_refs)
        self.tx_nm_pdu_refs = self.eval_children(tx_nm_pdu_refs)
        self.nm_coord_cluster = nm_coord_cluster
        self.nm_coordinator_role = nm_coordinator_role
        self.nm_node_id = nm_node_id
        self.nm_passive_mode_enabled = nm_passive_mode_enabled
        self.nm_variant = nm_variant


AnyBusspecificNmEcu = TypeVar('AnyBusspecificNmEcu', bound=BusspecificNmEcu)
AnyNmNode = TypeVar('AnyNmNode', bound=NmNode)


class NmCluster(Identifiable, Generic[AnyNmNode]):
    def __init__(
            self,
            communication_cluster_ref: str | None = None,
            nm_nodes: Iterable[AnyNmNode] | None = None,
            nm_light_timeout: float | None = None,
            nm_channel_sleep_master: bool | None = None,
            nm_node_detection_enabled: bool | None = None,
            nm_node_id_enabled: bool | None = None,
            nm_pnc_participation: bool | None = None,
            nm_repeat_msg_ind_enabled: bool | None = None,
            nm_synchronizing_network: bool | None = None,
            pnc_cluster_vector_length: int | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.communication_cluster_ref = communication_cluster_ref
        self.nm_nodes = self._set_parent(nm_nodes)
        self.nm_light_timeout = nm_light_timeout
        self.nm_channel_sleep_master = nm_channel_sleep_master
        self.nm_node_detection_enabled = nm_node_detection_enabled
        self.nm_node_id_enabled = nm_node_id_enabled
        self.nm_pnc_participation = nm_pnc_participation
        self.nm_repeat_msg_ind_enabled = nm_repeat_msg_ind_enabled
        self.nm_synchronizing_network = nm_synchronizing_network
        self.pnc_cluster_vector_length = pnc_cluster_vector_length

    @property
    def _findable_children(self) -> Iterable[ArObject]:
        yield from self.nm_nodes


@dataclass(repr=False)
class NmClusterCoupling(ArObject):
    """Abstract"""


class NmEcu(Identifiable):
    def __init__(
            self,
            ecu_instance_ref: str,
            bus_dependent_nm_ecus: Iterable[AnyBusspecificNmEcu] | None = None,
            nm_coordinator: NmCoordinator | None = None,
            nm_cycletime_main_function: float | None = None,
            nm_bus_synchronization_enabled: bool | None = None,
            nm_com_control_enabled: bool | None = None,
            nm_pdu_rx_indication_enabled: bool | None = None,
            nm_remote_sleep_ind_enabled: bool | None = None,
            nm_state_change_ind_enabled: bool | None = None,
            nm_user_data_enabled: bool | None = None,
            nm_repeat_msg_ind_enabled: bool | None = None,
            nm_node_detection_enabled: bool | None = None,
            nm_node_id_enabled: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.ecu_instance_ref = ecu_instance_ref
        self.bus_dependent_nm_ecus = self.eval_children(bus_dependent_nm_ecus)
        self.nm_coordinator = nm_coordinator
        self.nm_cycletime_main_function = nm_cycletime_main_function
        self.nm_bus_synchronization_enabled = nm_bus_synchronization_enabled
        self.nm_com_control_enabled = nm_com_control_enabled
        self.nm_pdu_rx_indication_enabled = nm_pdu_rx_indication_enabled
        self.nm_remote_sleep_ind_enabled = nm_remote_sleep_ind_enabled
        self.nm_state_change_ind_enabled = nm_state_change_ind_enabled
        self.nm_user_data_enabled = nm_user_data_enabled
        self.nm_repeat_msg_ind_enabled = nm_repeat_msg_ind_enabled
        self.nm_node_detection_enabled = nm_node_detection_enabled
        self.nm_node_id_enabled = nm_node_id_enabled


AnyNmCluster = TypeVar('AnyNmCluster', bound=NmCluster)
AnyNmClusterCoupling = TypeVar('AnyNmClusterCoupling', bound=NmClusterCoupling)


class NmConfig(Element):
    def __init__(
            self,
            nm_clusters: Iterable[AnyNmCluster] | None = None,
            nm_cluster_couplings: Iterable[AnyNmClusterCoupling] | None = None,
            nm_if_ecus: Iterable[NmEcu] | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.nm_clusters = self._set_parent(nm_clusters)
        self.nm_cluster_couplings = self.eval_children(nm_cluster_couplings)
        self.nm_if_ecus = self._set_parent(nm_if_ecus)

    @property
    def _findable_children(self) -> Iterable[ArObject]:
        yield from self.nm_clusters
        yield from self.nm_if_ecus
