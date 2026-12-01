"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCR_I16.CLINICAL_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.ORC import ORC

from .CCR_I16_CLINICAL_ORDER_DETAIL import CCR_I16_CLINICAL_ORDER_DETAIL
from .CCR_I16_CLINICAL_ORDER_TIMING import CCR_I16_CLINICAL_ORDER_TIMING

_CCR_I16_CLINICAL_ORDER_DETAIL = CCR_I16_CLINICAL_ORDER_DETAIL
_CCR_I16_CLINICAL_ORDER_TIMING = CCR_I16_CLINICAL_ORDER_TIMING
_CTI = CTI
_ORC = ORC


class CCR_I16_CLINICAL_ORDER(HL7Group):
    """HL7 v2 CCR_I16.CLINICAL_ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        CLINICAL_ORDER_TIMING (Optional[List[CCR_I16_CLINICAL_ORDER_TIMING]]): optional
        CLINICAL_ORDER_DETAIL (List[CCR_I16_CLINICAL_ORDER_DETAIL]): required
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'CCR_I16.CLINICAL_ORDER'
    version = '2.7.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('CLINICAL_ORDER_TIMING', _CCR_I16_CLINICAL_ORDER_TIMING, 2, 0, None, 'group'),
        Member('CLINICAL_ORDER_DETAIL', _CCR_I16_CLINICAL_ORDER_DETAIL, 3, 1, None, 'group'),
        Member('CTI', _CTI, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CLINICAL_ORDER_TIMING', _CCR_I16_CLINICAL_ORDER_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('CLINICAL_ORDER_DETAIL', _CCR_I16_CLINICAL_ORDER_DETAIL, 3, 1, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('CTI', _CTI, 4, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    CLINICAL_ORDER_TIMING: Optional[List[_CCR_I16_CLINICAL_ORDER_TIMING]] = Field(
        default=None,
        title="CLINICAL_ORDER_TIMING",
    )

    CLINICAL_ORDER_DETAIL: List[_CCR_I16_CLINICAL_ORDER_DETAIL] = Field(
        min_length=1,
        title="CLINICAL_ORDER_DETAIL",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
