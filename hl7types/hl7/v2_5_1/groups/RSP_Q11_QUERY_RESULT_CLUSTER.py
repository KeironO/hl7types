"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RSP_Q11.QUERY_RESULT_CLUSTER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.LCH import LCH
from ..segments.LOC import LOC
from ..segments.LRL import LRL
from ..segments.MFE import MFE

from .RSP_Q11_MF_LOC_DEPT import RSP_Q11_MF_LOC_DEPT

_LCH = LCH
_LOC = LOC
_LRL = LRL
_MFE = MFE
_RSP_Q11_MF_LOC_DEPT = RSP_Q11_MF_LOC_DEPT


class RSP_Q11_QUERY_RESULT_CLUSTER(HL7Group):
    """HL7 v2 RSP_Q11.QUERY_RESULT_CLUSTER group.

    Attributes:
        MFE (MFE): Master File Entry, required
        LOC (LOC): Location Identification, required
        LCH (Optional[List[LCH]]): Location Characteristic, optional
        LRL (Optional[List[LRL]]): Location Relationship, optional
        MF_LOC_DEPT (List[RSP_Q11_MF_LOC_DEPT]): required
    """

    group_name = 'RSP_Q11.QUERY_RESULT_CLUSTER'
    version = '2.5.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('LOC', _LOC, 2, 1, 1, 'segment'),
        Member('LCH', _LCH, 3, 0, None, 'segment'),
        Member('LRL', _LRL, 4, 0, None, 'segment'),
        Member('MF_LOC_DEPT', _RSP_Q11_MF_LOC_DEPT, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('LOC', _LOC, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('LCH', _LCH, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('LRL', _LRL, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('MF_LOC_DEPT', _RSP_Q11_MF_LOC_DEPT, 5, 1, None, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    LOC: _LOC = Field(
        title="LOC",
        description="Location Identification",
    )

    LCH: Optional[List[_LCH]] = Field(
        default=None,
        title="LCH",
        description="Location Characteristic",
    )

    LRL: Optional[List[_LRL]] = Field(
        default=None,
        title="LRL",
        description="Location Relationship",
    )

    MF_LOC_DEPT: List[_RSP_Q11_MF_LOC_DEPT] = Field(
        min_length=1,
        title="MF_LOC_DEPT",
    )

    model_config = ConfigDict(populate_by_name=True)
