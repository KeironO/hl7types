"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: SRM_S01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2

from .SRM_S01_OBSERVATION import SRM_S01_OBSERVATION

_DG1 = DG1
_PID = PID
_PV1 = PV1
_PV2 = PV2
_SRM_S01_OBSERVATION = SRM_S01_OBSERVATION


class SRM_S01_PATIENT(HL7Group):
    """HL7 v2 SRM_S01.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PV1 (Optional[PV1]): Patient Visit, optional
        PV2 (Optional[PV2]): Patient Visit - Additional Information, optional
        OBSERVATION (Optional[List[SRM_S01_OBSERVATION]]): optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
    """

    group_name = 'SRM_S01.PATIENT'
    version = '2.8.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PV1', _PV1, 2, 0, 1, 'segment'),
        Member('PV2', _PV2, 3, 0, 1, 'segment'),
        Member('OBSERVATION', _SRM_S01_OBSERVATION, 4, 0, None, 'group'),
        Member('DG1', _DG1, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PV1', _PV1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PV2', _PV2, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBSERVATION', _SRM_S01_OBSERVATION, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('DG1', _DG1, 5, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="Patient Visit",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="Patient Visit - Additional Information",
    )

    OBSERVATION: Optional[List[_SRM_S01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    model_config = ConfigDict(populate_by_name=True)
