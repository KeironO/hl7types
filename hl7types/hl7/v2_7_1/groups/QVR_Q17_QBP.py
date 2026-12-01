"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: QVR_Q17.QBP
Type: Group
"""
from __future__ import annotations

from typing import Optional, Any
from pydantic import ConfigDict
from hl7types.hl7 import HL7Group, Member, Particle


class QVR_Q17_QBP(HL7Group):
    """HL7 v2 QVR_Q17.QBP group.

    Attributes:
        anyhl7segment (Optional[Any]): optional
    """

    group_name = 'QVR_Q17.QBP'
    version = '2.7.1'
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
