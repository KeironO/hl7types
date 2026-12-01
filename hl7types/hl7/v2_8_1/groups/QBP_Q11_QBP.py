"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: QBP_Q11.QBP
Type: Group
"""
from __future__ import annotations

from typing import Optional, Any
from pydantic import ConfigDict
from hl7types.hl7 import HL7Group, Member, Particle


class QBP_Q11_QBP(HL7Group):
    """HL7 v2 QBP_Q11.QBP group.

    Attributes:
        anyhl7segment (Optional[Any]): optional
    """

    group_name = 'QBP_Q11.QBP'
    version = '2.8.1'
    declared_members = (
        Member('anyhl7segment', None, 1, 0, 1, 'wildcard'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('anyhl7segment', None, 1, 0, 1, 'wildcard')),
        )),
    )

    anyhl7segment: Optional[Any] = None

    model_config = ConfigDict(populate_by_name=True)
