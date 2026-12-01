"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: QBP_Q13.QBP
Type: Group
"""
from __future__ import annotations

from typing import Optional, Any
from pydantic import ConfigDict
from hl7types.hl7 import HL7Group, Member, Particle


class QBP_Q13_QBP(HL7Group):
    """HL7 v2 QBP_Q13.QBP group.

    Attributes:
        anyzsegment (Optional[Any]): optional
    """

    group_name = 'QBP_Q13.QBP'
    version = '2.4'
    declared_members = (
        Member('anyzsegment', None, 1, 0, 1, 'unresolved'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('anyzsegment', None, 1, 0, 1, 'unresolved')),
        )),
    )

    anyzsegment: Optional[Any] = None

    model_config = ConfigDict(populate_by_name=True)
