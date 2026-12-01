"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CRM_C01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CSP import CSP
from ..segments.CSR import CSR
from ..segments.PID import PID
from ..segments.PV1 import PV1

_CSP = CSP
_CSR = CSR
_PID = PID
_PV1 = PV1


class CRM_C01_PATIENT(HL7Group):
    """HL7 v2 CRM_C01.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PV1 (Optional[PV1]): PV1 - patient visit segment-, optional
        CSR (CSR): CSR - clinical study registration segment, required
        CSP (Optional[List[CSP]]): CSP - clinical study phase segment, optional
    """

    group_name = 'CRM_C01.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PV1', _PV1, 2, 0, 1, 'segment'),
        Member('CSR', _CSR, 3, 1, 1, 'segment'),
        Member('CSP', _CSP, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PV1', _PV1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('CSR', _CSR, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('CSP', _CSP, 4, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PV1 - patient visit segment-",
    )

    CSR: _CSR = Field(
        title="CSR",
        description="CSR - clinical study registration segment",
    )

    CSP: Optional[List[_CSP]] = Field(
        default=None,
        title="CSP",
        description="CSP - clinical study phase segment",
    )

    model_config = ConfigDict(populate_by_name=True)
