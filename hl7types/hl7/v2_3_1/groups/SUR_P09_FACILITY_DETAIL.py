"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SUR_P09.FACILITY_DETAIL
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.FAC import FAC
from ..segments.NTE import NTE
from ..segments.PDC import PDC

_FAC = FAC
_NTE = NTE
_PDC = PDC


class SUR_P09_FACILITY_DETAIL(HL7Group):
    """HL7 v2 SUR_P09.FACILITY_DETAIL group.

    Attributes:
        FAC (FAC): FAC - facility segment, required
        PDC (PDC): PDC - product detail country segment, required
        NTE (NTE): NTE - notes and comments segment, required
    """

    group_name = 'SUR_P09.FACILITY_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('FAC', _FAC, 1, 1, 1, 'segment'),
        Member('PDC', _PDC, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('FAC', _FAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PDC', _PDC, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('NTE', _NTE, 3, 1, 1, 'segment')),
        )),
    )

    FAC: _FAC = Field(
        title="FAC",
        description="FAC - facility segment",
    )

    PDC: _PDC = Field(
        title="PDC",
        description="PDC - product detail country segment",
    )

    NTE: _NTE = Field(
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
