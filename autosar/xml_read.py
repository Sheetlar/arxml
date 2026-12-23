import logging
from pathlib import Path
from xml.etree.ElementTree import Element, ElementTree

from autosar.misc import not_none
from autosar.model.data_type.datatype import ImplementationDataType, ImplementationDataTypeElement
from autosar.model.package import Package
from autosar.model.system import System
from autosar.parser.admin_data_parser import AdminDataParser
from autosar.parser.package_parser import BetterPackageParser
from autosar.top_level import Autosar
from autosar.workspace import get_xml_namespace, remove_namespace

logger = logging.getLogger(__name__)


def model_from_xml(xml_root: Element) -> Autosar:
    def parse_package(ar_package: Element) -> Package | None:
        pp = BetterPackageParser(found)
        package = pp.parse_element(ar_package)
        nie.update(pp.not_implemented_elements)
        uke.update(pp.unknown_elements)
        return package

    ad_parser = AdminDataParser()
    admin_data = ad_parser.parse_element(xml_root.find('ADMIN-DATA'))
    ar_packages = xml_root.findall('AR-PACKAGES/AR-PACKAGE')
    found = {
        System: [],
        ImplementationDataType: [],
        ImplementationDataTypeElement: [],
    }
    nie: set[str] = set()
    uke: set[str] = set()
    model = Autosar(
        packages=filter(not_none, map(parse_package, ar_packages)),
        admin_data=admin_data,
        systems=found[System],
    )
    logger.debug(f'Not implemented elements: {(nie or None)!r}')
    logger.debug(f'Unknown elements: {(uke or None)!r}')
    return model


def read_model_xml(xml_file: Path) -> Autosar:
    arxml_tree = ElementTree()
    arxml_tree.parse(xml_file)
    arxml_root = arxml_tree.getroot()
    if arxml_root is None:
        raise ValueError('Missing root element in ARXML file')
    ns = get_xml_namespace(arxml_root)
    if ns is not None:
        remove_namespace(arxml_root, ns)
    return model_from_xml(arxml_root)
