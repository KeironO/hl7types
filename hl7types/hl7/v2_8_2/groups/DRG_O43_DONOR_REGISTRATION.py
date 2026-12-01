"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DRG_O43.DONOR_REGISTRATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PV1 import PV1

_NTE = NTE
_PV1 = PV1


class DRG_O43_DONOR_REGISTRATION(HL7Group):
    """HL7 v2 DRG_O43.DONOR_REGISTRATION group.

    Attributes:
        PV1 (Optional[PV1]): Patient Visit, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'DRG_O43.DONOR_REGISTRATION'
    version = '2.8.2'
    declared_members = (
        Member('PV1', _PV1, 1, 0, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PV1', _PV1, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="Patient Visit",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
