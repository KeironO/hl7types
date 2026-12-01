"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: BAR_P01.VISIT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ACC import ACC
from ..segments.AL1 import AL1
from ..segments.DB1 import DB1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.GT1 import GT1
from ..segments.NK1 import NK1
from ..segments.OBX import OBX
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2
from ..segments.UB1 import UB1
from ..segments.UB2 import UB2

from .BAR_P01_INSURANCE import BAR_P01_INSURANCE
from .BAR_P01_PROCEDURE import BAR_P01_PROCEDURE

_ACC = ACC
_AL1 = AL1
_BAR_P01_INSURANCE = BAR_P01_INSURANCE
_BAR_P01_PROCEDURE = BAR_P01_PROCEDURE
_DB1 = DB1
_DG1 = DG1
_DRG = DRG
_GT1 = GT1
_NK1 = NK1
_OBX = OBX
_PV1 = PV1
_PV2 = PV2
_UB1 = UB1
_UB2 = UB2


class BAR_P01_VISIT(HL7Group):
    """HL7 v2 BAR_P01.VISIT group.

    Attributes:
        PV1 (Optional[PV1]): PV1 - patient visit segment-, optional
        PV2 (Optional[PV2]): PV2 - patient visit - additional information segment, optional
        DB1 (Optional[List[DB1]]): DB1 - Disability segment, optional
        OBX (Optional[List[OBX]]): OBX - observation/result segment, optional
        AL1 (Optional[List[AL1]]): AL1 - patient allergy information segment, optional
        DG1 (Optional[List[DG1]]): DG1 - diagnosis segment, optional
        DRG (Optional[DRG]): DRG - diagnosis related group segment, optional
        PROCEDURE (Optional[List[BAR_P01_PROCEDURE]]): optional
        GT1 (Optional[List[GT1]]): GT1 - guarantor segment, optional
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
        INSURANCE (Optional[List[BAR_P01_INSURANCE]]): optional
        ACC (Optional[ACC]): ACC - accident segment, optional
        UB1 (Optional[UB1]): UB1 - UB82 data segment, optional
        UB2 (Optional[UB2]): UB2 - UB92 data segment, optional
    """

    group_name = 'BAR_P01.VISIT'
    version = '2.3.1'
    declared_members = (
        Member('PV1', _PV1, 1, 0, 1, 'segment'),
        Member('PV2', _PV2, 2, 0, 1, 'segment'),
        Member('DB1', _DB1, 3, 0, None, 'segment'),
        Member('OBX', _OBX, 4, 0, None, 'segment'),
        Member('AL1', _AL1, 5, 0, None, 'segment'),
        Member('DG1', _DG1, 6, 0, None, 'segment'),
        Member('DRG', _DRG, 7, 0, 1, 'segment'),
        Member('PROCEDURE', _BAR_P01_PROCEDURE, 8, 0, None, 'group'),
        Member('GT1', _GT1, 9, 0, None, 'segment'),
        Member('NK1', _NK1, 10, 0, None, 'segment'),
        Member('INSURANCE', _BAR_P01_INSURANCE, 11, 0, None, 'group'),
        Member('ACC', _ACC, 12, 0, 1, 'segment'),
        Member('UB1', _UB1, 13, 0, 1, 'segment'),
        Member('UB2', _UB2, 14, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PV1', _PV1, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PV2', _PV2, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('DB1', _DB1, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBX', _OBX, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('AL1', _AL1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('DG1', _DG1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('DRG', _DRG, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('PROCEDURE', _BAR_P01_PROCEDURE, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, None, member=Member('GT1', _GT1, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('NK1', _NK1, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('INSURANCE', _BAR_P01_INSURANCE, 11, 0, None, 'group')),
            Particle('member', (1, 12), 0, 1, member=Member('ACC', _ACC, 12, 0, 1, 'segment')),
            Particle('member', (1, 13), 0, 1, member=Member('UB1', _UB1, 13, 0, 1, 'segment')),
            Particle('member', (1, 14), 0, 1, member=Member('UB2', _UB2, 14, 0, 1, 'segment')),
        )),
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PV1 - patient visit segment-",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="PV2 - patient visit - additional information segment",
    )

    DB1: Optional[List[_DB1]] = Field(
        default=None,
        title="DB1",
        description="DB1 - Disability segment",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="OBX - observation/result segment",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="AL1 - patient allergy information segment",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="DG1 - diagnosis segment",
    )

    DRG: Optional[_DRG] = Field(
        default=None,
        title="DRG",
        description="DRG - diagnosis related group segment",
    )

    PROCEDURE: Optional[List[_BAR_P01_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="GT1 - guarantor segment",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="NK1 - next of kin / associated parties segment-",
    )

    INSURANCE: Optional[List[_BAR_P01_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ACC: Optional[_ACC] = Field(
        default=None,
        title="ACC",
        description="ACC - accident segment",
    )

    UB1: Optional[_UB1] = Field(
        default=None,
        title="UB1",
        description="UB1 - UB82 data segment",
    )

    UB2: Optional[_UB2] = Field(
        default=None,
        title="UB2",
        description="UB2 - UB92 data segment",
    )

    model_config = ConfigDict(populate_by_name=True)
