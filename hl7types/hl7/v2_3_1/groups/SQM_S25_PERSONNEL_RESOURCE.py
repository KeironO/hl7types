"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SQM_S25.PERSONNEL_RESOURCE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AIP import AIP
from ..segments.APR import APR

_AIP = AIP
_APR = APR


class SQM_S25_PERSONNEL_RESOURCE(HL7Group):
    """HL7 v2 SQM_S25.PERSONNEL_RESOURCE group.

    Attributes:
        AIP (AIP): AIP - appointment information - personnel resource segment, required
        APR (Optional[APR]): APR - appointment preferences segment, optional
    """

    group_name = 'SQM_S25.PERSONNEL_RESOURCE'
    version = '2.3.1'
    declared_members = (
        Member('AIP', _AIP, 1, 1, 1, 'segment'),
        Member('APR', _APR, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('AIP', _AIP, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('APR', _APR, 2, 0, 1, 'segment')),
        )),
    )

    AIP: _AIP = Field(
        title="AIP",
        description=(
            "AIP - appointment information - personnel resource segment"
        ),
    )

    APR: Optional[_APR] = Field(
        default=None,
        title="APR",
        description="APR - appointment preferences segment",
    )

    model_config = ConfigDict(populate_by_name=True)
