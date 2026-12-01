"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DFT_P11.FINANCIAL_PROCEDURE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PR1 import PR1
from ..segments.PRT import PRT
from ..segments.ROL import ROL

_PR1 = PR1
_PRT = PRT
_ROL = ROL


class DFT_P11_FINANCIAL_PROCEDURE(HL7Group):
    """HL7 v2 DFT_P11.FINANCIAL_PROCEDURE group.

    Attributes:
        PR1 (PR1): Procedures, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
    """

    group_name = 'DFT_P11.FINANCIAL_PROCEDURE'
    version = '2.8.2'
    declared_members = (
        Member('PR1', _PR1, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ROL', _ROL, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PR1', _PR1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROL', _ROL, 3, 0, None, 'segment')),
        )),
    )

    PR1: _PR1 = Field(
        title="PR1",
        description="Procedures",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
