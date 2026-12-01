"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCI_I22.MEDICATION_HISTORY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.ORC import ORC

from .CCI_I22_MEDICATION_ADMINISTRATION_DETAIL import CCI_I22_MEDICATION_ADMINISTRATION_DETAIL
from .CCI_I22_MEDICATION_ENCODING_DETAIL import CCI_I22_MEDICATION_ENCODING_DETAIL
from .CCI_I22_MEDICATION_ORDER_DETAIL import CCI_I22_MEDICATION_ORDER_DETAIL

_CCI_I22_MEDICATION_ADMINISTRATION_DETAIL = CCI_I22_MEDICATION_ADMINISTRATION_DETAIL
_CCI_I22_MEDICATION_ENCODING_DETAIL = CCI_I22_MEDICATION_ENCODING_DETAIL
_CCI_I22_MEDICATION_ORDER_DETAIL = CCI_I22_MEDICATION_ORDER_DETAIL
_CTI = CTI
_ORC = ORC


class CCI_I22_MEDICATION_HISTORY(HL7Group):
    """HL7 v2 CCI_I22.MEDICATION_HISTORY group.

    Attributes:
        ORC (ORC): Common Order, required
        MEDICATION_ORDER_DETAIL (Optional[CCI_I22_MEDICATION_ORDER_DETAIL]): optional
        MEDICATION_ENCODING_DETAIL (Optional[CCI_I22_MEDICATION_ENCODING_DETAIL]): optional
        MEDICATION_ADMINISTRATION_DETAIL (Optional[List[CCI_I22_MEDICATION_ADMINISTRATION_DETAIL]]): optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'CCI_I22.MEDICATION_HISTORY'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('MEDICATION_ORDER_DETAIL', _CCI_I22_MEDICATION_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('MEDICATION_ENCODING_DETAIL', _CCI_I22_MEDICATION_ENCODING_DETAIL, 3, 0, 1, 'group'),
        Member('MEDICATION_ADMINISTRATION_DETAIL', _CCI_I22_MEDICATION_ADMINISTRATION_DETAIL, 4, 0, None, 'group'),
        Member('CTI', _CTI, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('MEDICATION_ORDER_DETAIL', _CCI_I22_MEDICATION_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('MEDICATION_ENCODING_DETAIL', _CCI_I22_MEDICATION_ENCODING_DETAIL, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('MEDICATION_ADMINISTRATION_DETAIL', _CCI_I22_MEDICATION_ADMINISTRATION_DETAIL, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('CTI', _CTI, 5, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    MEDICATION_ORDER_DETAIL: Optional[_CCI_I22_MEDICATION_ORDER_DETAIL] = Field(
        default=None,
        title="MEDICATION_ORDER_DETAIL",
    )

    MEDICATION_ENCODING_DETAIL: Optional[_CCI_I22_MEDICATION_ENCODING_DETAIL] = Field(
        default=None,
        title="MEDICATION_ENCODING_DETAIL",
    )

    MEDICATION_ADMINISTRATION_DETAIL: Optional[List[_CCI_I22_MEDICATION_ADMINISTRATION_DETAIL]] = Field(
        default=None,
        title="MEDICATION_ADMINISTRATION_DETAIL",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
