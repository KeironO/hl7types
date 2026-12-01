"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCM_I21.CLINICAL_HISTORY_OBJECT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ACC import ACC
from ..segments.AL1 import AL1
from ..segments.DB1 import DB1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.IAM import IAM
from ..segments.OBR import OBR
from ..segments.ODS import ODS
from ..segments.PDA import PDA
from ..segments.PR1 import PR1
from ..segments.RF1 import RF1
from ..segments.RMI import RMI

_ACC = ACC
_AL1 = AL1
_DB1 = DB1
_DG1 = DG1
_DRG = DRG
_IAM = IAM
_OBR = OBR
_ODS = ODS
_PDA = PDA
_PR1 = PR1
_RF1 = RF1
_RMI = RMI


class CCM_I21_CLINICAL_HISTORY_OBJECT(HL7Group):
    """HL7 v2 CCM_I21.CLINICAL_HISTORY_OBJECT group.

    Attributes:
        OBR (Optional[OBR]): Observation Request, optional
        ODS (Optional[ODS]): Dietary Orders, Supplements, and Preferences, optional
        PR1 (Optional[PR1]): Procedures, optional
        RF1 (Optional[RF1]): Referral Information, optional
        AL1 (Optional[AL1]): Patient Allergy Information, optional
        IAM (Optional[IAM]): Patient Adverse Reaction Information, optional
        ACC (Optional[ACC]): Accident, optional
        RMI (Optional[RMI]): Risk Management Incident, optional
        DB1 (Optional[DB1]): Disability, optional
        DG1 (Optional[DG1]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        PDA (Optional[PDA]): Patient Death and Autopsy, optional
    """

    group_name = 'CCM_I21.CLINICAL_HISTORY_OBJECT'
    version = '2.7.1'
    declared_members = (
        Member('OBR', _OBR, 1, 0, 1, 'segment'),
        Member('ODS', _ODS, 2, 0, 1, 'segment'),
        Member('PR1', _PR1, 3, 0, 1, 'segment'),
        Member('RF1', _RF1, 4, 0, 1, 'segment'),
        Member('AL1', _AL1, 5, 0, 1, 'segment'),
        Member('IAM', _IAM, 6, 0, 1, 'segment'),
        Member('ACC', _ACC, 7, 0, 1, 'segment'),
        Member('RMI', _RMI, 8, 0, 1, 'segment'),
        Member('DB1', _DB1, 9, 0, 1, 'segment'),
        Member('DG1', _DG1, 10, 0, 1, 'segment'),
        Member('DRG', _DRG, 11, 0, 1, 'segment'),
        Member('PDA', _PDA, 12, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('ODS', _ODS, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PR1', _PR1, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('RF1', _RF1, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('AL1', _AL1, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('IAM', _IAM, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 1, 1, member=Member('ACC', _ACC, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 1, 1, member=Member('RMI', _RMI, 8, 1, 1, 'segment')),
            Particle('member', (1, 9), 1, 1, member=Member('DB1', _DB1, 9, 1, 1, 'segment')),
            Particle('member', (1, 10), 1, 1, member=Member('DG1', _DG1, 10, 1, 1, 'segment')),
            Particle('member', (1, 11), 1, 1, member=Member('DRG', _DRG, 11, 1, 1, 'segment')),
            Particle('member', (1, 12), 1, 1, member=Member('PDA', _PDA, 12, 1, 1, 'segment')),
        )),
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="Observation Request",
    )

    ODS: Optional[_ODS] = Field(
        default=None,
        title="ODS",
        description="Dietary Orders, Supplements, and Preferences",
    )

    PR1: Optional[_PR1] = Field(
        default=None,
        title="PR1",
        description="Procedures",
    )

    RF1: Optional[_RF1] = Field(
        default=None,
        title="RF1",
        description="Referral Information",
    )

    AL1: Optional[_AL1] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    IAM: Optional[_IAM] = Field(
        default=None,
        title="IAM",
        description="Patient Adverse Reaction Information",
    )

    ACC: Optional[_ACC] = Field(
        default=None,
        title="ACC",
        description="Accident",
    )

    RMI: Optional[_RMI] = Field(
        default=None,
        title="RMI",
        description="Risk Management Incident",
    )

    DB1: Optional[_DB1] = Field(
        default=None,
        title="DB1",
        description="Disability",
    )

    DG1: Optional[_DG1] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    DRG: Optional[_DRG] = Field(
        default=None,
        title="DRG",
        description="Diagnosis Related Group",
    )

    PDA: Optional[_PDA] = Field(
        default=None,
        title="PDA",
        description="Patient Death and Autopsy",
    )

    model_config = ConfigDict(populate_by_name=True)
