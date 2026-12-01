"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DFT_P11.VISIT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.PV2 import PV2
from ..segments.ROL import ROL

_PRT = PRT
_PV2 = PV2
_ROL = ROL


class DFT_P11_VISIT(HL7Group):
    """HL7 v2 DFT_P11.VISIT group.

    Attributes:
        PV2 (PV2): Patient Visit - Additional Information, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
    """

    group_name = 'DFT_P11.VISIT'
    version = '2.8.2'
    declared_members = (
        Member('PV2', _PV2, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ROL', _ROL, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PV2', _PV2, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROL', _ROL, 3, 0, None, 'segment')),
        )),
    )

    PV2: _PV2 = Field(
        title="PV2",
        description="Patient Visit - Additional Information",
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
