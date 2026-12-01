"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_K23.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID

_PID = PID


class RSP_K23_QUERY_RESPONSE(HL7Group):
    """HL7 v2 RSP_K23.QUERY_RESPONSE group.

    Attributes:
        PID (PID): Patient Identification, required
    """

    group_name = 'RSP_K23.QUERY_RESPONSE'
    version = '2.7.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
