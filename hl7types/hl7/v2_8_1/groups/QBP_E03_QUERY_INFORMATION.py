"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: QBP_E03.QUERY_INFORMATION
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.QPD import QPD
from ..segments.RCP import RCP

_QPD = QPD
_RCP = RCP


class QBP_E03_QUERY_INFORMATION(HL7Group):
    """HL7 v2 QBP_E03.QUERY_INFORMATION group.

    Attributes:
        QPD (Optional[QPD]): Query Parameter Definition, optional
        RCP (Optional[RCP]): Response Control Parameter, optional
    """

    group_name = 'QBP_E03.QUERY_INFORMATION'
    version = '2.8.1'
    declared_members = (
        Member('QPD', _QPD, 1, 0, 1, 'segment'),
        Member('RCP', _RCP, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('QPD', _QPD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RCP', _RCP, 2, 1, 1, 'segment')),
        )),
    )

    QPD: Optional[_QPD] = Field(
        default=None,
        title="QPD",
        description="Query Parameter Definition",
    )

    RCP: Optional[_RCP] = Field(
        default=None,
        title="RCP",
        description="Response Control Parameter",
    )

    model_config = ConfigDict(populate_by_name=True)
