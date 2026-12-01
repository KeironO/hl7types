"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SQM_S25.REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.APR import APR
from ..segments.ARQ import ARQ
from ..segments.PID import PID

from .SQM_S25_RESOURCES import SQM_S25_RESOURCES

_APR = APR
_ARQ = ARQ
_PID = PID
_SQM_S25_RESOURCES = SQM_S25_RESOURCES


class SQM_S25_REQUEST(HL7Group):
    """HL7 v2 SQM_S25.REQUEST group.

    Attributes:
        ARQ (ARQ): ARQ - appointment request segment, required
        APR (Optional[APR]): APR - appointment preferences segment, optional
        PID (Optional[PID]): PID - patient identification segment, optional
        RESOURCES (List[SQM_S25_RESOURCES]): required
    """

    group_name = 'SQM_S25.REQUEST'
    version = '2.3.1'
    declared_members = (
        Member('ARQ', _ARQ, 1, 1, 1, 'segment'),
        Member('APR', _APR, 2, 0, 1, 'segment'),
        Member('PID', _PID, 3, 0, 1, 'segment'),
        Member('RESOURCES', _SQM_S25_RESOURCES, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ARQ', _ARQ, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('APR', _APR, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PID', _PID, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('RESOURCES', _SQM_S25_RESOURCES, 4, 1, None, 'group')),
        )),
    )

    ARQ: _ARQ = Field(
        title="ARQ",
        description="ARQ - appointment request segment",
    )

    APR: Optional[_APR] = Field(
        default=None,
        title="APR",
        description="APR - appointment preferences segment",
    )

    PID: Optional[_PID] = Field(
        default=None,
        title="PID",
        description="PID - patient identification segment",
    )

    RESOURCES: List[_SQM_S25_RESOURCES] = Field(
        min_length=1,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
