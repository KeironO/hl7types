"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7
Class: ADT_A06
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ACC import ACC
from ..segments.AL1 import AL1
from ..segments.ARV import ARV
from ..segments.DB1 import DB1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.EVN import EVN
from ..segments.GT1 import GT1
from ..segments.MRG import MRG
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.OBX import OBX
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2
from ..segments.ROL import ROL
from ..segments.SFT import SFT
from ..segments.UAC import UAC
from ..segments.UB1 import UB1
from ..segments.UB2 import UB2

from ..groups.ADT_A06_INSURANCE import ADT_A06_INSURANCE
from ..groups.ADT_A06_PROCEDURE import ADT_A06_PROCEDURE

_ACC = ACC
_ADT_A06_INSURANCE = ADT_A06_INSURANCE
_ADT_A06_PROCEDURE = ADT_A06_PROCEDURE
_AL1 = AL1
_ARV = ARV
_DB1 = DB1
_DG1 = DG1
_DRG = DRG
_EVN = EVN
_GT1 = GT1
_MRG = MRG
_MSH = MSH
_NK1 = NK1
_OBX = OBX
_PD1 = PD1
_PID = PID
_PV1 = PV1
_PV2 = PV2
_ROL = ROL
_SFT = SFT
_UAC = UAC
_UB1 = UB1
_UB2 = UB2


class ADT_A06(HL7Message):
    """ADT/ACK -  Change an outpatient to an inpatient (S3.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        ROL (Optional[List[ROL]]): Role, optional
        MRG (Optional[MRG]): Merge Patient Information, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        PV1 (PV1): Patient Visit, required
        PV2 (Optional[PV2]): Patient Visit - Additional Information, optional
        DB1 (Optional[List[DB1]]): Disability, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        PROCEDURE (Optional[List[ADT_A06_PROCEDURE]]): optional
        GT1 (Optional[List[GT1]]): Guarantor, optional
        INSURANCE (Optional[List[ADT_A06_INSURANCE]]): optional
        ACC (Optional[ACC]): Accident, optional
        UB1 (Optional[UB1]): UB82, optional
        UB2 (Optional[UB2]): Uniform Billing Data, optional
    """

    structure_id = 'ADT_A06'
    version = '2.7'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('PID', _PID, 5, 1, 1, 'segment'),
        Member('PD1', _PD1, 6, 0, 1, 'segment'),
        Member('ARV', _ARV, 7, 0, None, 'segment'),
        Member('ROL', _ROL, 8, 0, None, 'segment'),
        Member('MRG', _MRG, 9, 0, 1, 'segment'),
        Member('NK1', _NK1, 10, 0, None, 'segment'),
        Member('PV1', _PV1, 11, 1, 1, 'segment'),
        Member('PV2', _PV2, 12, 0, 1, 'segment'),
        Member('DB1', _DB1, 13, 0, None, 'segment'),
        Member('OBX', _OBX, 14, 0, None, 'segment'),
        Member('AL1', _AL1, 15, 0, None, 'segment'),
        Member('DG1', _DG1, 16, 0, None, 'segment'),
        Member('DRG', _DRG, 17, 0, 1, 'segment'),
        Member('PROCEDURE', _ADT_A06_PROCEDURE, 18, 0, None, 'group'),
        Member('GT1', _GT1, 19, 0, None, 'segment'),
        Member('INSURANCE', _ADT_A06_INSURANCE, 20, 0, None, 'group'),
        Member('ACC', _ACC, 21, 0, 1, 'segment'),
        Member('UB1', _UB1, 22, 0, 1, 'segment'),
        Member('UB2', _UB2, 23, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EVN', _EVN, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('PID', _PID, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PD1', _PD1, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('ARV', _ARV, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('ROL', _ROL, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, 1, member=Member('MRG', _MRG, 9, 0, 1, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('NK1', _NK1, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 1, 1, member=Member('PV1', _PV1, 11, 1, 1, 'segment')),
            Particle('member', (1, 12), 0, 1, member=Member('PV2', _PV2, 12, 0, 1, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('ARV', _ARV, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 0, None, member=Member('ROL', _ROL, 14, 0, None, 'segment')),
            Particle('member', (1, 15), 0, None, member=Member('DB1', _DB1, 15, 0, None, 'segment')),
            Particle('member', (1, 16), 0, None, member=Member('OBX', _OBX, 16, 0, None, 'segment')),
            Particle('member', (1, 17), 0, None, member=Member('AL1', _AL1, 17, 0, None, 'segment')),
            Particle('member', (1, 18), 0, None, member=Member('DG1', _DG1, 18, 0, None, 'segment')),
            Particle('member', (1, 19), 0, 1, member=Member('DRG', _DRG, 19, 0, 1, 'segment')),
            Particle('member', (1, 20), 0, None, member=Member('PROCEDURE', _ADT_A06_PROCEDURE, 20, 0, None, 'group')),
            Particle('member', (1, 21), 0, None, member=Member('GT1', _GT1, 21, 0, None, 'segment')),
            Particle('member', (1, 22), 0, None, member=Member('INSURANCE', _ADT_A06_INSURANCE, 22, 0, None, 'group')),
            Particle('member', (1, 23), 0, 1, member=Member('ACC', _ACC, 23, 0, 1, 'segment')),
            Particle('member', (1, 24), 0, 1, member=Member('UB1', _UB1, 24, 0, 1, 'segment')),
            Particle('member', (1, 25), 0, 1, member=Member('UB2', _UB2, 25, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    UAC: Optional[_UAC] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    EVN: _EVN = Field(
        title="EVN",
        description="Event Type",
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

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    MRG: Optional[_MRG] = Field(
        default=None,
        title="MRG",
        description="Merge Patient Information",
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

    DB1: Optional[List[_DB1]] = Field(
        default=None,
        title="DB1",
        description="Disability",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    DRG: Optional[_DRG] = Field(
        default=None,
        title="DRG",
        description="Diagnosis Related Group",
    )

    PROCEDURE: Optional[List[_ADT_A06_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    INSURANCE: Optional[List[_ADT_A06_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ACC: Optional[_ACC] = Field(
        default=None,
        title="ACC",
        description="Accident",
    )

    UB1: Optional[_UB1] = Field(
        default=None,
        title="UB1",
        description="UB82",
    )

    UB2: Optional[_UB2] = Field(
        default=None,
        title="UB2",
        description="Uniform Billing Data",
    )

    model_config = ConfigDict(populate_by_name=True)
