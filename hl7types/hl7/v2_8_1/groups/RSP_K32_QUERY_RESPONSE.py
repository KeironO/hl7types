"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_K32.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NK1 import NK1
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2
from ..segments.QRI import QRI

_NK1 = NK1
_PD1 = PD1
_PID = PID
_PV1 = PV1
_PV2 = PV2
_QRI = QRI


class RSP_K32_QUERY_RESPONSE(HL7Group):
    """HL7 v2 RSP_K32.QUERY_RESPONSE group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        PV1 (PV1): Patient Visit, required
        PV2 (Optional[PV2]): Patient Visit - Additional Information, optional
        QRI (Optional[QRI]): Query Response Instance, optional
    """

    group_name = 'RSP_K32.QUERY_RESPONSE'
    version = '2.8.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('NK1', _NK1, 3, 0, None, 'segment'),
        Member('PV1', _PV1, 4, 1, 1, 'segment'),
        Member('PV2', _PV2, 5, 0, 1, 'segment'),
        Member('QRI', _QRI, 6, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NK1', _NK1, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PV1', _PV1, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PV2', _PV2, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('QRI', _QRI, 6, 0, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="Patient Additional Demographic",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="Patient Visit",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="Patient Visit - Additional Information",
    )

    QRI: Optional[_QRI] = Field(
        default=None,
        title="QRI",
        description="Query Response Instance",
    )

    model_config = ConfigDict(populate_by_name=True)
