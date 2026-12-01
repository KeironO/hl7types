"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_K11.ROW_DEFINITION
Type: Group
"""
from __future__ import annotations

from typing import Any
from pydantic import ConfigDict
from hl7types.hl7 import HL7Group, Member, Particle


class RSP_K11_ROW_DEFINITION(HL7Group):
    """HL7 v2 RSP_K11.ROW_DEFINITION group.

    Attributes:
        anyhl7segment (Any): required
    """

    group_name = 'RSP_K11.ROW_DEFINITION'
    version = '2.7.1'
    declared_members = (
        Member('anyhl7segment', None, 1, 1, 1, 'wildcard'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('anyhl7segment', None, 1, 1, 1, 'wildcard')),
        )),
    )

    anyhl7segment: Any

    model_config = ConfigDict(populate_by_name=True)
