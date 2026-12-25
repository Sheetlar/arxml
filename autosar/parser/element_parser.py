from typing import TypeVar

from autosar.model.element import Element as ArElement
from autosar.parser.collection_parser import CollectionParser
from autosar.parser.communication.can_tp import CanTpConfigParser
from autosar.parser.communication.do_ip import DoIpTpConfigParser
from autosar.parser.communication.e2e_wrapper import EndToEndProtectionSetParser
from autosar.parser.communication.ethernet import (
    SocketConnectionIPduIdentifierSetParser,
    ServiceInstanceCollectionSetParser,
    EthTpConfigParser,
    SomeIpTpConfigParser,
    SomeIpSdClientServiceInstanceConfigParser,
    SomeIpSdServerServiceInstanceConfigParser,
    SomeIpSdClientEventGroupTimingConfigParser,
    SomeIpSdServerEventGroupTimingConfigParser,
    ConsumedProvidedServiceInstanceGroupParser,
)
from autosar.parser.communication.frame import (
    CanFrameParser,
    GenericEthernetFrameParser,
    Ieee1722TpFrameParser,
    UserDefinedEthernetFrameParser,
    FlexrayFrameParser,
    LinEventTriggeredFrameParser,
    LinSporadicFrameParser,
    LinUnconditionalFrameParser,
)
from autosar.parser.communication.nm import NmConfigParser
from autosar.parser.communication.pdu import (
    GeneralPurposePduParser,
    NmPduParser,
    UserDefinedPduParser,
    ContainerIPduParser,
    DcmIPduParser,
    GeneralPurposeIPduParser,
    ISignalIPduParser,
    J1939DcmIPduParser,
    J1939ProtectedIPduParser,
    MultiplexedIPduParser,
    NPduParser,
    SecuredIPduParser,
    UserDefinedIPduParser,
    ISignalIPduGroupParser,
    PdurIPduGroupParser,
    GeneralPurposeConnectionParser,
)
from autosar.parser.communication.secure_comm import (
    SecureCommunicationPropsSetParser,
    CryptoServicePrimitiveParser,
    CryptoServiceKeyParser,
    CryptoServiceQueueParser,
    CryptoEllipticCurvePropsParser,
    CryptoSignatureSchemeParser,
    CryptoServiceCertificateParser,
)
from autosar.parser.communication.signal import (
    ISignalParser,
    ISignalGroupParser,
    SystemSignalParser,
    SystemSignalGroupParser,
)
from autosar.parser.data_type import (
    CompuMethodParser,
    PhysicalDimensionParser,
    UnitParser,
    DataConstrParser,
    ImplementationDataTypeParser,
    SwBaseTypeParser,
    ApplicationPrimitiveDataTypeParser,
    ApplicationArrayDataTypeParser,
    ApplicationRecordDataTypeParser,
)
from autosar.parser.global_time.domain import GlobalTimeDomainParser
from autosar.parser.parser_base import ParserSelector
from autosar.parser.system.system_parser import SystemParser
from autosar.parser.topology.clusters import EthernetClusterParser, CanClusterParser
from autosar.parser.topology.ecu_parser import EcuInstanceParser
from autosar.parser.topology.ethernet.coupling_port import CouplingElementParser
from autosar.parser.topology.gateway import GatewayParser
from autosar.parser.topology.tcp_ip_props import EthTcpIpPropsParser
from autosar.parser.transformation import (
    DataTransformationSetParser,
    TransformationPropsSetParser,
    E2EProfileCompatibilityPropsParser,
    TlvDataIdDefinitionSetParser,
)
from autosar.parser.value_spec_parser import ConstantSpecificationParser

E = TypeVar('E', bound=ArElement)


class ElementParserSelector(ParserSelector[E]):
    _not_implemented = {'SW-ADDR-METHOD', 'SW-RECORD-LAYOUT'}
    _tag_map = {
        'SYSTEM': SystemParser,
        'CAN-CLUSTER': CanClusterParser,
        'ETHERNET-CLUSTER': EthernetClusterParser,
        'COUPLING-ELEMENT': CouplingElementParser,
        'ECU-INSTANCE': EcuInstanceParser,
        'ETH-TCP-IP-PROPS': EthTcpIpPropsParser,
        'GATEWAY': GatewayParser,
        'CAN-FRAME': CanFrameParser,
        'FLEXRAY-FRAME': GenericEthernetFrameParser,
        'GENERIC-ETHERNET-FRAME': Ieee1722TpFrameParser,
        'IEEE-1722-TP-ETHERNET-FRAME': UserDefinedEthernetFrameParser,
        'USER-DEFINED-ETHERNET-FRAME': FlexrayFrameParser,
        'LIN-EVENT-TRIGGERED-FRAME': LinEventTriggeredFrameParser,
        'LIN-SPORADIC-FRAME': LinSporadicFrameParser,
        'LIN-UNCONDITIONAL-FRAME': LinUnconditionalFrameParser,
        'GENERAL-PURPOSE-PDU': GeneralPurposePduParser,
        'NM-PDU': NmPduParser,
        'USER-DEFINED-PDU': UserDefinedPduParser,
        'CONTAINER-I-PDU': ContainerIPduParser,
        'DCM-I-PDU': DcmIPduParser,
        'GENERAL-PURPOSE-I-PDU': GeneralPurposeIPduParser,
        'I-SIGNAL-I-PDU': ISignalIPduParser,
        'J-1939-DCM-I-PDU': J1939DcmIPduParser,
        'J-1939-I-PDU': J1939ProtectedIPduParser,
        'MULTIPLEXED-I-PDU': MultiplexedIPduParser,
        'N-PDU': NPduParser,
        'SECURED-I-PDU': SecuredIPduParser,
        'USER-DEFINED-I-PDU': UserDefinedIPduParser,
        'I-SIGNAL-I-PDU-GROUP': ISignalIPduGroupParser,
        'PDUR-I-PDU-GROUP': PdurIPduGroupParser,
        'GENERAL-PURPOSE-CONNECTION': GeneralPurposeConnectionParser,
        'END-TO-END-PROTECTION-SET': EndToEndProtectionSetParser,
        'SOCKET-CONNECTION-IPDU-IDENTIFIER-SET': SocketConnectionIPduIdentifierSetParser,
        'SERVICE-INSTANCE-COLLECTION-SET': ServiceInstanceCollectionSetParser,
        'SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG': SomeIpSdClientServiceInstanceConfigParser,
        'SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG': SomeIpSdServerServiceInstanceConfigParser,
        'SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG': SomeIpSdClientEventGroupTimingConfigParser,
        'SOMEIP-SD-SERVER-EVENT-GROUP-TIMING-CONFIG': SomeIpSdServerEventGroupTimingConfigParser,
        'CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP': ConsumedProvidedServiceInstanceGroupParser,
        'I-SIGNAL': ISignalParser,
        'I-SIGNAL-GROUP': ISignalGroupParser,
        'SYSTEM-SIGNAL': SystemSignalParser,
        'SYSTEM-SIGNAL-GROUP': SystemSignalGroupParser,
        'SECURE-COMMUNICATION-PROPS-SET': SecureCommunicationPropsSetParser,
        'CRYPTO-SERVICE-PRIMITIVE': CryptoServicePrimitiveParser,
        'CRYPTO-SERVICE-KEY': CryptoServiceKeyParser,
        'CRYPTO-SERVICE-QUEUE': CryptoServiceQueueParser,
        'CRYPTO-ELLIPTIC-CURVE-PROPS': CryptoEllipticCurvePropsParser,
        'CRYPTO-SIGNATURE-SCHEME': CryptoSignatureSchemeParser,
        'CRYPTO-SERVICE-CERTIFICATE': CryptoServiceCertificateParser,
        'CAN-TP-CONFIG': CanTpConfigParser,
        'DO-IP-TP-CONFIG': DoIpTpConfigParser,
        'ETH-TP-CONFIG': EthTpConfigParser,
        'SOMEIP-TP-CONFIG': SomeIpTpConfigParser,
        'NM-CONFIG': NmConfigParser,
        'DATA-TRANSFORMATION-SET': DataTransformationSetParser,
        'TRANSFORMATION-PROPS-SET': TransformationPropsSetParser,
        'E-2-E-PROFILE-COMPATIBILITY-PROPS': E2EProfileCompatibilityPropsParser,
        'TLV-DATA-ID-DEFINITION-SET': TlvDataIdDefinitionSetParser,
        'COLLECTION': CollectionParser,
        'CONSTANT-SPECIFICATION': ConstantSpecificationParser,
        'GLOBAL-TIME-DOMAIN': GlobalTimeDomainParser,
        'COMPU-METHOD': CompuMethodParser,
        'PHYSICAL-DIMENSION': PhysicalDimensionParser,
        'UNIT': UnitParser,
        'DATA-CONSTR': DataConstrParser,
        'IMPLEMENTATION-DATA-TYPE': ImplementationDataTypeParser,
        'SW-BASE-TYPE': SwBaseTypeParser,
        'APPLICATION-PRIMITIVE-DATA-TYPE': ApplicationPrimitiveDataTypeParser,
        'APPLICATION-ARRAY-DATA-TYPE': ApplicationArrayDataTypeParser,
        'APPLICATION-RECORD-DATA-TYPE': ApplicationRecordDataTypeParser,
    }
