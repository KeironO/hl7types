"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E15.ADJUSTMENT_PAYEE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ADJ import ADJ
from ..segments.PRT import PRT
from ..segments.ROL import ROL

_ADJ = ADJ
_PRT = PRT
_ROL = ROL


class EHC_E15_ADJUSTMENT_PAYEE(HL7Group):
    """HL7 v2 EHC_E15.ADJUSTMENT_PAYEE group.

    Attributes:
        ADJ (ADJ): Adjustment, required
        PRT (Optional[PRT]): Participation Information, optional
        ROL (Optional[ROL]): Role, optional
    """

    group_name = 'EHC_E15.ADJUSTMENT_PAYEE'
    version = '2.8.2'
    declared_members = (
        Member('ADJ', _ADJ, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, 1, 'segment'),
        Member('ROL', _ROL, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ADJ', _ADJ, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PRT', _PRT, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ROL', _ROL, 3, 0, 1, 'segment')),
        )),
    )

    ADJ: _ADJ = Field(
        title="ADJ",
        description="Adjustment",
    )

    PRT: Optional[_PRT] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
