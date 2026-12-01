"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPL_O37.GUARANTOR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GT1 import GT1
from ..segments.NTE import NTE

_GT1 = GT1
_NTE = NTE


class OPL_O37_GUARANTOR(HL7Group):
    """HL7 v2 OPL_O37.GUARANTOR group.

    Attributes:
        GT1 (GT1): Guarantor, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'OPL_O37.GUARANTOR'
    version = '2.8.2'
    declared_members = (
        Member('GT1', _GT1, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('GT1', _GT1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    GT1: _GT1 = Field(
        title="GT1",
        description="Guarantor",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
