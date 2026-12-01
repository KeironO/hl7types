"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORU_R01.COMMON_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .ORU_R01_ORDER_DOCUMENT import ORU_R01_ORDER_DOCUMENT

_ORC = ORC
_ORU_R01_ORDER_DOCUMENT = ORU_R01_ORDER_DOCUMENT
_PRT = PRT


class ORU_R01_COMMON_ORDER(HL7Group):
    """HL7 v2 ORU_R01.COMMON_ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ORDER_DOCUMENT (Optional[ORU_R01_ORDER_DOCUMENT]): optional
    """

    group_name = 'ORU_R01.COMMON_ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ORDER_DOCUMENT', _ORU_R01_ORDER_DOCUMENT, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ORDER_DOCUMENT', _ORU_R01_ORDER_DOCUMENT, 3, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ORDER_DOCUMENT: Optional[_ORU_R01_ORDER_DOCUMENT] = Field(
        default=None,
        title="ORDER_DOCUMENT",
    )

    model_config = ConfigDict(populate_by_name=True)
