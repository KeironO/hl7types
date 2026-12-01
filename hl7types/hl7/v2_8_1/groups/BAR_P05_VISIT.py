"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: BAR_P05.VISIT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ABS import ABS
from ..segments.ACC import ACC
from ..segments.AL1 import AL1
from ..segments.BLC import BLC
from ..segments.DB1 import DB1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.GT1 import GT1
from ..segments.NK1 import NK1
from ..segments.OBX import OBX
from ..segments.PRT import PRT
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2
from ..segments.RMI import RMI
from ..segments.ROL import ROL
from ..segments.UB1 import UB1
from ..segments.UB2 import UB2

from .BAR_P05_INSURANCE import BAR_P05_INSURANCE
from .BAR_P05_PROCEDURE import BAR_P05_PROCEDURE

_ABS = ABS
_ACC = ACC
_AL1 = AL1
_BAR_P05_INSURANCE = BAR_P05_INSURANCE
_BAR_P05_PROCEDURE = BAR_P05_PROCEDURE
_BLC = BLC
_DB1 = DB1
_DG1 = DG1
_DRG = DRG
_GT1 = GT1
_NK1 = NK1
_OBX = OBX
_PRT = PRT
_PV1 = PV1
_PV2 = PV2
_RMI = RMI
_ROL = ROL
_UB1 = UB1
_UB2 = UB2


class BAR_P05_VISIT(HL7Group):
    """HL7 v2 BAR_P05.VISIT group.

    Attributes:
        PV1 (Optional[PV1]): Patient Visit, optional
        PV2 (Optional[PV2]): Patient Visit - Additional Information, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
        DB1 (Optional[List[DB1]]): Disability, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        PROCEDURE (Optional[List[BAR_P05_PROCEDURE]]): optional
        GT1 (Optional[List[GT1]]): Guarantor, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        INSURANCE (Optional[List[BAR_P05_INSURANCE]]): optional
        ACC (Optional[ACC]): Accident, optional
        UB1 (Optional[UB1]): optional
        UB2 (Optional[UB2]): Uniform Billing Data, optional
        ABS (Optional[ABS]): Abstract, optional
        BLC (Optional[List[BLC]]): Blood Code, optional
        RMI (Optional[RMI]): Risk Management Incident, optional
    """

    group_name = 'BAR_P05.VISIT'
    version = '2.8.1'
    declared_members = (
        Member('PV1', _PV1, 1, 0, 1, 'segment'),
        Member('PV2', _PV2, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ROL', _ROL, 4, 0, None, 'segment'),
        Member('DB1', _DB1, 5, 0, None, 'segment'),
        Member('OBX', _OBX, 6, 0, None, 'segment'),
        Member('AL1', _AL1, 7, 0, None, 'segment'),
        Member('DG1', _DG1, 8, 0, None, 'segment'),
        Member('DRG', _DRG, 9, 0, 1, 'segment'),
        Member('PROCEDURE', _BAR_P05_PROCEDURE, 10, 0, None, 'group'),
        Member('GT1', _GT1, 11, 0, None, 'segment'),
        Member('NK1', _NK1, 12, 0, None, 'segment'),
        Member('INSURANCE', _BAR_P05_INSURANCE, 13, 0, None, 'group'),
        Member('ACC', _ACC, 14, 0, 1, 'segment'),
        Member('UB1', _UB1, 15, 0, 1, 'segment'),
        Member('UB2', _UB2, 16, 0, 1, 'segment'),
        Member('ABS', _ABS, 17, 0, 1, 'segment'),
        Member('BLC', _BLC, 18, 0, None, 'segment'),
        Member('RMI', _RMI, 19, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PV1', _PV1, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PV2', _PV2, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ROL', _ROL, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('DB1', _DB1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('OBX', _OBX, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('AL1', _AL1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('DG1', _DG1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, 1, member=Member('DRG', _DRG, 9, 0, 1, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('PROCEDURE', _BAR_P05_PROCEDURE, 10, 0, None, 'group')),
            Particle('member', (1, 11), 0, None, member=Member('GT1', _GT1, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('NK1', _NK1, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('INSURANCE', _BAR_P05_INSURANCE, 13, 0, None, 'group')),
            Particle('member', (1, 14), 0, 1, member=Member('ACC', _ACC, 14, 0, 1, 'segment')),
            Particle('member', (1, 15), 0, 1, member=Member('UB1', _UB1, 15, 0, 1, 'segment')),
            Particle('member', (1, 16), 0, 1, member=Member('UB2', _UB2, 16, 0, 1, 'segment')),
            Particle('member', (1, 17), 0, 1, member=Member('ABS', _ABS, 17, 0, 1, 'segment')),
            Particle('member', (1, 18), 0, None, member=Member('BLC', _BLC, 18, 0, None, 'segment')),
            Particle('member', (1, 19), 0, 1, member=Member('RMI', _RMI, 19, 0, 1, 'segment')),
        )),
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

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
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

    PROCEDURE: Optional[List[_BAR_P05_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    INSURANCE: Optional[List[_BAR_P05_INSURANCE]] = Field(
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
    )

    UB2: Optional[_UB2] = Field(
        default=None,
        title="UB2",
        description="Uniform Billing Data",
    )

    ABS: Optional[_ABS] = Field(
        default=None,
        title="ABS",
        description="Abstract",
    )

    BLC: Optional[List[_BLC]] = Field(
        default=None,
        title="BLC",
        description="Blood Code",
    )

    RMI: Optional[_RMI] = Field(
        default=None,
        title="RMI",
        description="Risk Management Incident",
    )

    model_config = ConfigDict(populate_by_name=True)
