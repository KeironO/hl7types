"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RQP_I04
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.GT1 import GT1
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.NTE import NTE
from ..segments.PID import PID

from ..groups.RQP_I04_PROVIDER import RQP_I04_PROVIDER

_GT1 = GT1
_MSH = MSH
_NK1 = NK1
_NTE = NTE
_PID = PID
_RQP_I04_PROVIDER = RQP_I04_PROVIDER


class RQP_I04(HL7Message):
    """RQD/RPI - Request for patient demographic data.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        PROVIDER (List[RQP_I04_PROVIDER]): required
        PID (PID): PID - patient identification segment, required
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
        GT1 (Optional[List[GT1]]): GT1 - guarantor segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    structure_id = 'RQP_I04'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('PROVIDER', _RQP_I04_PROVIDER, 2, 1, None, 'group'),
        Member('PID', _PID, 3, 1, 1, 'segment'),
        Member('NK1', _NK1, 4, 0, None, 'segment'),
        Member('GT1', _GT1, 5, 0, None, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PROVIDER', _RQP_I04_PROVIDER, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('PID', _PID, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NK1', _NK1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('GT1', _GT1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    PROVIDER: List[_RQP_I04_PROVIDER] = Field(
        min_length=1,
        title="PROVIDER",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="NK1 - next of kin / associated parties segment-",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="GT1 - guarantor segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
