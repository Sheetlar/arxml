from typing import Iterable

from autosar.model.data_type.semantics import CompuScaleConstantContents, CompuConstTextContent, CompuMethod
from autosar.model.transformation.sets import TransformationTechnology
from autosar.model.transformation.e2e import EndToEndTransformationDescription
from autosar.model.data_type.datatype import (
    DataConstr,
)
from autosar.model.data_type.application import ApplicationDataType, ApplicationPrimitiveDataType, ApplicationArrayDataType, ApplicationRecordDataType
from autosar.model.element import DataElement
from autosar.extractor.common import (
    DataType,
    ScalableDataType,
    BitfieldDataType,
    EnumDataType,
    Array,
    get_max_value,
    get_type_by_range,
)
from autosar.extractor.e2e import e2e_profiles
from autosar.misc import HasLogger


class ExtractedDataType(HasLogger):
    def __init__(
            self,
            data_element: DataElement,
            transformations: Iterable[TransformationTechnology],
            *args, **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self._ws = data_element.root_ws()
        self._transformations = transformations
        self._logger.debug(f'Extracting {data_element.name}')
        self.root_type = self._ws.find(data_element.type_ref)
        self.elements = {}
        try:
            self._extract_e2e_transform()
            elements = self._recursive_element_extract(self.root_type)
            self.elements.update(elements)
        except NotImplementedError:
            self.elements = None

    def _extract_e2e_transform(self):
        for transform in self._transformations:
            if transform.protocol != 'E2E':
                continue
            description, = transform.transformation_descriptions
            if not isinstance(description, EndToEndTransformationDescription):
                continue
            profile = description.profile_name
            if profile not in e2e_profiles:
                raise NotImplementedError
            self.elements.update(e2e_profiles[profile])

    def _recursive_element_extract(
            self,
            element_type: ApplicationDataType,
            prefix: str = '',
    ) -> dict[str, DataType]:
        if isinstance(element_type, ApplicationRecordDataType):
            if prefix != '':
                prefix = f'{prefix}_'
            result = {}
            for field in element_type.elements:
                field_element = self._ws.find(field.type_ref)
                field_result = self._recursive_element_extract(
                    field_element,
                    f'{prefix}{field.name}',
                )
                result.update(field_result)
            return result
        if isinstance(element_type, ApplicationArrayDataType):
            element = self._ws.find(element_type.element.type_ref)
            size = element_type.element.array_size
            if element_type.element.size_semantics != 'FIXED-SIZE':
                if element_type.element.size_handling != 'ALL-INDICES-SAME-ARRAY-SIZE':
                    raise NotImplementedError
                size = (1, size)
            result = self._recursive_element_extract(element)
            return {prefix: Array(element_type.name, result, size)}
        if isinstance(element_type, ApplicationPrimitiveDataType):
            if prefix == '' and element_type.name is not None:
                prefix = element_type.name
            return {prefix: self._get_data_type(element_type)}
        raise NotImplementedError

    def _get_data_type(self, element_type: ApplicationPrimitiveDataType) -> DataType:
        compu_method: CompuMethod = self._ws.find(element_type.compu_method_ref)
        if compu_method is None:
            raise NotImplementedError
        name = compu_method.name
        if name in self._ws.type_references:
            dtype = self._ws.type_references[name]
        else:
            if element_type.data_constraint_ref is None:
                raise NotImplementedError
            constraint: DataConstr = self._ws.find(element_type.data_constraint_ref)
            dtype = get_type_by_range(
                constraint.lower_limit,
                constraint.upper_limit,
            )
        unit_factor = 1
        if compu_method.unit_ref is not None:
            unit = self._ws.find(compu_method.unit_ref)
            unit_factor = unit.factor
            if isinstance(unit_factor, str):
                pass
        match compu_method.category:
            case 'IDENTICAL':
                return ScalableDataType(name, dtype, 1 / unit_factor)
            case 'LINEAR':
                if compu_method.int_to_phys is None:
                    raise NotImplementedError
                scale_element, = compu_method.int_to_phys.elements
                scale = scale_element.offset + scale_element.numerator / scale_element.denominator
                return ScalableDataType(name, dtype, scale / unit_factor)
            case 'TEXTTABLE':
                mapping = {}
                for e in compu_method.int_to_phys.elements:
                    if e.lower_limit != e.upper_limit:
                        raise NotImplementedError
                    mapping[e.lower_limit] = e.short_label
                return EnumDataType(name, dtype, mapping)
            case 'BITFIELD_TEXTTABLE':
                values_off = {}
                values_on = {}
                for e in compu_method.int_to_phys.elements:
                    if (not isinstance(e.compu_scale_contents, CompuScaleConstantContents)
                            or not isinstance(e.compu_scale_contents.compu_const.compu_const_content_type, CompuConstTextContent)):
                        raise NotImplementedError
                    if e.lower_limit != e.upper_limit:
                        raise NotImplementedError
                    if e.lower_limit == 0:
                        values_off[e.mask] = e.text_value
                    values_on[e.mask] = str(e.lower_limit)
                try:
                    desc = {m: (values_off[m], v) for m, v in values_on.items()}
                except KeyError:
                    raise NotImplementedError
                return BitfieldDataType(name, dtype, desc)
            case 'SCALE_LINEAR_AND_TEXTTABLE':
                scale_elem, = tuple(x for x in compu_method.int_to_phys.elements if x.text_value is None)
                numerator = scale_elem.numerator
                if isinstance(scale_elem.upper_limit, float) and numerator == 1:
                    numerator = round(scale_elem.upper_limit / get_max_value(dtype), 5)
                scale = scale_elem.offset + numerator / scale_elem.denominator
                return ScalableDataType(name, dtype, scale / unit_factor)
            case _:
                raise NotImplementedError

    @staticmethod
    def check_size(element_len: int, array_size: int):
        return array_size * element_len <= 100000

    def __repr__(self):
        if self.elements is None:
            return f'{self.__class__.__name__}(NotImplemented)'
        return f'{self.__class__.__name__}(name={self.root_type.name!r}, elements_count={len(self.elements)})'
