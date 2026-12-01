"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RPA_I08
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ACC import ACC
from ..segments.AL1 import AL1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.GT1 import GT1
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.NTE import NTE
from ..segments.PID import PID
from ..segments.RF1 import RF1

from ..groups.RPA_I08_AUTHORIZATION import RPA_I08_AUTHORIZATION
from ..groups.RPA_I08_INSURANCE import RPA_I08_INSURANCE
from ..groups.RPA_I08_OBSERVATION import RPA_I08_OBSERVATION
from ..groups.RPA_I08_PROCEDURE import RPA_I08_PROCEDURE
from ..groups.RPA_I08_PROVIDER import RPA_I08_PROVIDER
from ..groups.RPA_I08_VISIT import RPA_I08_VISIT

_ACC = ACC
_AL1 = AL1
_DG1 = DG1
_DRG = DRG
_GT1 = GT1
_MSA = MSA
_MSH = MSH
_NK1 = NK1
_NTE = NTE
_PID = PID
_RF1 = RF1
_RPA_I08_AUTHORIZATION = RPA_I08_AUTHORIZATION
_RPA_I08_INSURANCE = RPA_I08_INSURANCE
_RPA_I08_OBSERVATION = RPA_I08_OBSERVATION
_RPA_I08_PROCEDURE = RPA_I08_PROCEDURE
_RPA_I08_PROVIDER = RPA_I08_PROVIDER
_RPA_I08_VISIT = RPA_I08_VISIT


class RPA_I08(HL7Message):
    """RQA/RPA - Request for treatment authorization information.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        MSA (MSA): MSA - message acknowledgment segment, required
        RF1 (Optional[RF1]): Referral Infomation, optional
        AUTHORIZATION (Optional[RPA_I08_AUTHORIZATION]): optional
        PROVIDER (List[RPA_I08_PROVIDER]): required
        PID (PID): PID - patient identification segment, required
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
        GT1 (Optional[List[GT1]]): GT1 - guarantor segment, optional
        INSURANCE (Optional[List[RPA_I08_INSURANCE]]): optional
        ACC (Optional[ACC]): ACC - accident segment, optional
        DG1 (Optional[List[DG1]]): DG1 - diagnosis segment, optional
        DRG (Optional[List[DRG]]): DRG - diagnosis related group segment, optional
        AL1 (Optional[List[AL1]]): AL1 - patient allergy information segment, optional
        PROCEDURE (List[RPA_I08_PROCEDURE]): required
        OBSERVATION (Optional[List[RPA_I08_OBSERVATION]]): optional
        VISIT (Optional[RPA_I08_VISIT]): optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    structure_id = 'RPA_I08'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('RF1', _RF1, 3, 0, 1, 'segment'),
        Member('AUTHORIZATION', _RPA_I08_AUTHORIZATION, 4, 0, 1, 'group'),
        Member('PROVIDER', _RPA_I08_PROVIDER, 5, 1, None, 'group'),
        Member('PID', _PID, 6, 1, 1, 'segment'),
        Member('NK1', _NK1, 7, 0, None, 'segment'),
        Member('GT1', _GT1, 8, 0, None, 'segment'),
        Member('INSURANCE', _RPA_I08_INSURANCE, 9, 0, None, 'group'),
        Member('ACC', _ACC, 10, 0, 1, 'segment'),
        Member('DG1', _DG1, 11, 0, None, 'segment'),
        Member('DRG', _DRG, 12, 0, None, 'segment'),
        Member('AL1', _AL1, 13, 0, None, 'segment'),
        Member('PROCEDURE', _RPA_I08_PROCEDURE, 14, 1, None, 'group'),
        Member('OBSERVATION', _RPA_I08_OBSERVATION, 15, 0, None, 'group'),
        Member('VISIT', _RPA_I08_VISIT, 16, 0, 1, 'group'),
        Member('NTE', _NTE, 17, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('RF1', _RF1, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('AUTHORIZATION', _RPA_I08_AUTHORIZATION, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, None, member=Member('PROVIDER', _RPA_I08_PROVIDER, 5, 1, None, 'group')),
            Particle('member', (1, 6), 1, 1, member=Member('PID', _PID, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('NK1', _NK1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('GT1', _GT1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('INSURANCE', _RPA_I08_INSURANCE, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, 1, member=Member('ACC', _ACC, 10, 0, 1, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('DG1', _DG1, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('DRG', _DRG, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('AL1', _AL1, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 1, None, member=Member('PROCEDURE', _RPA_I08_PROCEDURE, 14, 1, None, 'group')),
            Particle('member', (1, 15), 0, None, member=Member('OBSERVATION', _RPA_I08_OBSERVATION, 15, 0, None, 'group')),
            Particle('member', (1, 16), 0, 1, member=Member('VISIT', _RPA_I08_VISIT, 16, 0, 1, 'group')),
            Particle('member', (1, 17), 0, None, member=Member('NTE', _NTE, 17, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MSA - message acknowledgment segment",
    )

    RF1: Optional[_RF1] = Field(
        default=None,
        title="RF1",
        description="Referral Infomation",
    )

    AUTHORIZATION: Optional[_RPA_I08_AUTHORIZATION] = Field(
        default=None,
        title="AUTHORIZATION",
    )

    PROVIDER: List[_RPA_I08_PROVIDER] = Field(
        min_length=1,
        title="PROVIDER",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="NK1 - next of kin / associated parties segment-",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="GT1 - guarantor segment",
    )

    INSURANCE: Optional[List[_RPA_I08_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ACC: Optional[_ACC] = Field(
        default=None,
        title="ACC",
        description="ACC - accident segment",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="DG1 - diagnosis segment",
    )

    DRG: Optional[List[_DRG]] = Field(
        default=None,
        title="DRG",
        description="DRG - diagnosis related group segment",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="AL1 - patient allergy information segment",
    )

    PROCEDURE: List[_RPA_I08_PROCEDURE] = Field(
        min_length=1,
        title="PROCEDURE",
    )

    OBSERVATION: Optional[List[_RPA_I08_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    VISIT: Optional[_RPA_I08_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
