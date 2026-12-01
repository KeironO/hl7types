"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EHC_E24.PAYER_ADJUSTMENT
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ADJ import ADJ

_ADJ = ADJ


class EHC_E24_PAYER_ADJUSTMENT(HL7Group):
    """HL7 v2 EHC_E24.PAYER_ADJUSTMENT group.

    Attributes:
        ADJ (ADJ): Adjustment, required
    """

    group_name = 'EHC_E24.PAYER_ADJUSTMENT'
    version = '2.7.1'
    declared_members = (
        Member('ADJ', _ADJ, 1, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ADJ', _ADJ, 1, 1, 1, 'segment')),
        )),
    )

    ADJ: _ADJ = Field(
        title="ADJ",
        description="Adjustment",
    )

    model_config = ConfigDict(populate_by_name=True)
