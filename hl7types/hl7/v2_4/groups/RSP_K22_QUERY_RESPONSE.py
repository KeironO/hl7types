"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: RSP_K22.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.QRI import QRI

_PD1 = PD1
_PID = PID
_QRI = QRI


class RSP_K22_QUERY_RESPONSE(HL7Group):
    """HL7 v2 RSP_K22.QUERY_RESPONSE group.

    Attributes:
        PID (PID): Patient identification, required
        PD1 (Optional[PD1]): patient additional demographic, optional
        QRI (Optional[QRI]): Query Response Instance, optional
    """

    group_name = 'RSP_K22.QUERY_RESPONSE'
    version = '2.4'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('QRI', _QRI, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('QRI', _QRI, 3, 0, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="patient additional demographic",
    )

    QRI: Optional[_QRI] = Field(
        default=None,
        title="QRI",
        description="Query Response Instance",
    )

    model_config = ConfigDict(populate_by_name=True)
