"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E20.DIAGNOSIS
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.NTE import NTE

_DG1 = DG1
_NTE = NTE


class EHC_E20_DIAGNOSIS(HL7Group):
    """HL7 v2 EHC_E20.DIAGNOSIS group.

    Attributes:
        DG1 (DG1): Diagnosis, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'EHC_E20.DIAGNOSIS'
    version = '2.8.1'
    declared_members = (
        Member('DG1', _DG1, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('DG1', _DG1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    DG1: _DG1 = Field(
        title="DG1",
        description="Diagnosis",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
