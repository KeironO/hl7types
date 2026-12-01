"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E20.PAT_INFO
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ACC import ACC
from ..segments.OBX import OBX
from ..segments.PID import PID

from .EHC_E20_DIAGNOSIS import EHC_E20_DIAGNOSIS
from .EHC_E20_INSURANCE import EHC_E20_INSURANCE

_ACC = ACC
_EHC_E20_DIAGNOSIS = EHC_E20_DIAGNOSIS
_EHC_E20_INSURANCE = EHC_E20_INSURANCE
_OBX = OBX
_PID = PID


class EHC_E20_PAT_INFO(HL7Group):
    """HL7 v2 EHC_E20.PAT_INFO group.

    Attributes:
        PID (PID): Patient Identification, required
        ACC (Optional[List[ACC]]): Accident, optional
        INSURANCE (List[EHC_E20_INSURANCE]): required
        DIAGNOSIS (Optional[List[EHC_E20_DIAGNOSIS]]): optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'EHC_E20.PAT_INFO'
    version = '2.8.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('ACC', _ACC, 2, 0, None, 'segment'),
        Member('INSURANCE', _EHC_E20_INSURANCE, 3, 1, None, 'group'),
        Member('DIAGNOSIS', _EHC_E20_DIAGNOSIS, 4, 0, None, 'group'),
        Member('OBX', _OBX, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ACC', _ACC, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('INSURANCE', _EHC_E20_INSURANCE, 3, 1, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('DIAGNOSIS', _EHC_E20_DIAGNOSIS, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('OBX', _OBX, 5, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    ACC: Optional[List[_ACC]] = Field(
        default=None,
        title="ACC",
        description="Accident",
    )

    INSURANCE: List[_EHC_E20_INSURANCE] = Field(
        min_length=1,
        title="INSURANCE",
    )

    DIAGNOSIS: Optional[List[_EHC_E20_DIAGNOSIS]] = Field(
        default=None,
        title="DIAGNOSIS",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
