from dataclasses import dataclass, field
from itertools import chain
from typing import Iterable, TypeVar

from autosar.model.ar_object import ArObject
from autosar.model.element import Element
from autosar.model.base import Identifiable
from autosar.model.enums import (
    EthGlobalTimeMessageFormatEnum,
    GlobalTimePortRoleEnum,
    GlobalTimeCrcSupportEnum,
    GlobalTimeCrcValidationEnum,
    GlobalTimeIcvSupportEnum,
    GlobalTimeIcvVerificationEnum,
)


@dataclass(repr=False)
class GlobalTimeCorrectionProps(ArObject):
    allow_provider_rate_correction: bool | None = None
    offset_correction_adaption_interval: float | None = None
    offset_correction_jump_threshold: float | None = None
    rate_deviation_measurement_duration: float | None = None
    rate_correction_measurement_duration: float | None = None
    rate_corrections_per_measurement_duration: int | None = None
    rate_correction_threshold: int | None = None
    provider_rate_deviation_max: int | None = None


@dataclass(repr=False)
class NetworkSegmentIdentification(ArObject):
    network_segment_id: int | None = None


class GlobalTimeGateway(Identifiable):
    def __init__(
            self,
            master_ref: str,
            slave_ref: str,
            host_ref: str | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.master_ref = master_ref
        self.slave_ref = slave_ref
        self.host_ref = host_ref


@dataclass(repr=False)
class AbstractGlobalTimeDomainProps(ArObject):
    """Abstract"""


class AbstractGlobalTimeMaster(Identifiable):
    def __init__(
            self,
            communication_connector_ref: str | None = None,
            icv_secured: GlobalTimeIcvSupportEnum | None = None,
            immediate_resume_time: float | None = None,
            sync_period: float | None = None,
            is_system_wide_global_time_master: bool | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.communication_connector_ref = communication_connector_ref
        self.icv_secured = icv_secured
        self.immediate_resume_time = immediate_resume_time
        self.sync_period = sync_period
        self.is_system_wide_global_time_master = is_system_wide_global_time_master


class AbstractGlobalTimeSlave(Identifiable):
    def __init__(
            self,
            communication_connector_ref: str | None = None,
            icv_verification: GlobalTimeIcvVerificationEnum | None = None,
            follow_up_timeout_value: float | None = None,
            time_leap_future_threshold: float | None = None,
            time_leap_past_threshold: float | None = None,
            time_leap_healing_counter: int | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.communication_connector_ref = communication_connector_ref
        self.icv_verification = icv_verification
        self.follow_up_timeout_value = follow_up_timeout_value
        self.time_leap_future_threshold = time_leap_future_threshold
        self.time_leap_past_threshold = time_leap_past_threshold
        self.time_leap_healing_counter = time_leap_healing_counter


GlobalTimeDomainProps = TypeVar("GlobalTimeDomainProps", bound=AbstractGlobalTimeDomainProps)
GlobalTimeMaster = TypeVar('GlobalTimeMaster', bound=AbstractGlobalTimeMaster)
GlobalTimeSlave = TypeVar('GlobalTimeSlave', bound=AbstractGlobalTimeSlave)


@dataclass(repr=False)
class CanGlobalTimeDomainProps(AbstractGlobalTimeDomainProps):
    fup_data_id_list: list[int] = field(default_factory=list)
    sync_data_id_list: list[int] = field(default_factory=list)


class GlobalTimeCanMaster(AbstractGlobalTimeMaster):
    def __init__(
            self,
            crc_secured: GlobalTimeCrcSupportEnum | None = None,
            sync_confirmation_timeout: float | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.crc_secured = crc_secured
        self.sync_confirmation_timeout = sync_confirmation_timeout


class GlobalTimeCanSlave(AbstractGlobalTimeSlave):
    def __init__(
            self,
            crc_validated: GlobalTimeCrcValidationEnum | None = None,
            sequence_counter_jump_width: int | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.crc_validated = crc_validated
        self.sequence_counter_jump_width = sequence_counter_jump_width


@dataclass(repr=False)
class EthTSynCrcFlags(ArObject):
    crc_correction_field: bool | None = None
    crc_domain_number: bool | None = None
    crc_message_length: bool | None = None
    crc_precise_origin_timestamp: bool | None = None
    crc_sequence_id: bool | None = None
    crc_source_port_identity: bool | None = None


@dataclass(repr=False)
class EthGlobalTimeManagedCouplingPort(ArObject):
    coupling_port_ref: str | None = None
    global_time_port_role: GlobalTimePortRoleEnum | None = None
    global_time_tx_period: float | None = None
    pdelay_latency_threshold: float | None = None
    pdelay_request_period: float | None = None
    pdelay_resp_and_resp_follow_up_timeout: float | None = None
    pdelay_response_enabled: bool | None = None


@dataclass(repr=False)
class EthTSynSubTlvConfig(ArObject):
    status_sub_tlv: bool | None = None
    time_sub_tlv: bool | None = None
    user_data_sub_tlv: bool | None = None


@dataclass(repr=False)
class EthGlobalTimeDomainProps(AbstractGlobalTimeDomainProps):
    message_compliance: EthGlobalTimeMessageFormatEnum
    destination_physical_address: str | None = None
    vlan_priority: int | None = None
    fup_data_id_list: list[int] = field(default_factory=list)
    crc_flags: EthTSynCrcFlags | None = None
    managed_coupling_ports: list[EthGlobalTimeManagedCouplingPort] = field(default_factory=list)


class GlobalTimeEthMaster(AbstractGlobalTimeMaster):
    def __init__(
            self,
            crc_secured: GlobalTimeCrcSupportEnum | None = None,
            hold_over_time: float | None = None,
            sub_tlv_config: EthTSynSubTlvConfig | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.crc_secured = crc_secured
        self.hold_over_time = hold_over_time
        self.sub_tlv_config = sub_tlv_config


class GlobalTimeEthSlave(AbstractGlobalTimeSlave):
    def __init__(
            self,
            crc_validated: GlobalTimeCrcValidationEnum | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.crc_validated = crc_validated


@dataclass(repr=False)
class FrGlobalTimeDomainProps(AbstractGlobalTimeDomainProps):
    sync_data_id_list: list[int] = field(default_factory=list)


class GlobalTimeFrMaster(AbstractGlobalTimeMaster):
    def __init__(
            self,
            crc_secured: GlobalTimeCrcSupportEnum | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.crc_secured = crc_secured


class GlobalTimeFrSlave(AbstractGlobalTimeSlave):
    def __init__(
            self,
            crc_validated: GlobalTimeCrcValidationEnum | None = None,
            sequence_counter_jump_width: int | None = None,
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.crc_validated = crc_validated
        self.sequence_counter_jump_width = sequence_counter_jump_width


class UserDefinedGlobalTimeMaster(AbstractGlobalTimeMaster):
    pass


class UserDefinedGlobalTimeSlave(AbstractGlobalTimeSlave):
    pass


class GlobalTimeDomain(Element):
    def __init__(
            self,
            domain_id: int | None = None,
            icv_freshness_value_id: int | None = None,
            debounce_time: float | None = None,
            sync_loss_timeout: float | None = None,
            max_progression_mismatch_threshold: float | None = None,
            gateways: Iterable[GlobalTimeGateway] | None = None,
            global_time_correction_props: GlobalTimeCorrectionProps | None = None,
            network_segment_id: NetworkSegmentIdentification | None = None,
            global_time_domain_properties: Iterable[GlobalTimeDomainProps] | None = None,
            global_time_masters: Iterable[GlobalTimeMaster] | None = None,
            slaves: Iterable[GlobalTimeSlave] | None = None,
            global_time_sub_domain_refs: Iterable[str] = (),
            icv_secure_com_props_refs: Iterable[str] | None = None,
            pdu_triggering_refs: Iterable[str] | None = None,
            master: GlobalTimeMaster | None = None,
            sub_domain_refs: Iterable[str] = (),
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.domain_id = domain_id
        self.icv_freshness_value_id = icv_freshness_value_id
        self.debounce_time = debounce_time
        self.sync_loss_timeout = sync_loss_timeout
        self.max_progression_mismatch_threshold = max_progression_mismatch_threshold
        self.gateways = self._set_parent(gateways)
        self.global_time_correction_props = global_time_correction_props
        self.network_segment_id = network_segment_id
        self.global_time_domain_properties = self.eval_children(global_time_domain_properties)
        self.global_time_masters = self._set_parent(global_time_masters)
        self.slaves = self._set_parent(slaves)
        self.global_time_sub_domain_refs = self.eval_children(chain(global_time_sub_domain_refs, sub_domain_refs))
        self.icv_secure_com_props_refs = self.eval_children(icv_secure_com_props_refs)
        self.pdu_triggering_refs = self.eval_children(pdu_triggering_refs)
        if master is not None:
            self.global_time_masters.append(self._set_parent_single(master))
