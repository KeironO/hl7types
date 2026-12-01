"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: REF_I12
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
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.NTE import NTE
from ..segments.PID import PID
from ..segments.RF1 import RF1

from ..groups.REF_I12_AUTHORIZATION_CONTACT import REF_I12_AUTHORIZATION_CONTACT
from ..groups.REF_I12_INSURANCE import REF_I12_INSURANCE
from ..groups.REF_I12_OBSERVATION import REF_I12_OBSERVATION
from ..groups.REF_I12_PATIENT_VISIT import REF_I12_PATIENT_VISIT
from ..groups.REF_I12_PROCEDURE import REF_I12_PROCEDURE
from ..groups.REF_I12_PROVIDER import REF_I12_PROVIDER

_ACC = ACC
_AL1 = AL1
_DG1 = DG1
_DRG = DRG
_GT1 = GT1
_MSH = MSH
_NK1 = NK1
_NTE = NTE
_PID = PID
_REF_I12_AUTHORIZATION_CONTACT = REF_I12_AUTHORIZATION_CONTACT
_REF_I12_INSURANCE = REF_I12_INSURANCE
_REF_I12_OBSERVATION = REF_I12_OBSERVATION
_REF_I12_PATIENT_VISIT = REF_I12_PATIENT_VISIT
_REF_I12_PROCEDURE = REF_I12_PROCEDURE
_REF_I12_PROVIDER = REF_I12_PROVIDER
_RF1 = RF1


class REF_I12(HL7Message):
    """REF/RRI -  Patient referral.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        RF1 (Optional[RF1]): Referral Infomation, optional
        AUTHORIZATION_CONTACT (Optional[REF_I12_AUTHORIZATION_CONTACT]): optional
        PROVIDER (List[REF_I12_PROVIDER]): required
        PID (PID): PID - patient identification segment, required
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
        GT1 (Optional[List[GT1]]): GT1 - guarantor segment, optional
        INSURANCE (Optional[List[REF_I12_INSURANCE]]): optional
        ACC (Optional[ACC]): ACC - accident segment, optional
        DG1 (Optional[List[DG1]]): DG1 - diagnosis segment, optional
        DRG (Optional[List[DRG]]): DRG - diagnosis related group segment, optional
        AL1 (Optional[List[AL1]]): AL1 - patient allergy information segment, optional
        PROCEDURE (Optional[List[REF_I12_PROCEDURE]]): optional
        OBSERVATION (Optional[List[REF_I12_OBSERVATION]]): optional
        PATIENT_VISIT (Optional[REF_I12_PATIENT_VISIT]): optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    structure_id = 'REF_I12'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('RF1', _RF1, 2, 0, 1, 'segment'),
        Member('AUTHORIZATION_CONTACT', _REF_I12_AUTHORIZATION_CONTACT, 3, 0, 1, 'group'),
        Member('PROVIDER', _REF_I12_PROVIDER, 4, 1, None, 'group'),
        Member('PID', _PID, 5, 1, 1, 'segment'),
        Member('NK1', _NK1, 6, 0, None, 'segment'),
        Member('GT1', _GT1, 7, 0, None, 'segment'),
        Member('INSURANCE', _REF_I12_INSURANCE, 8, 0, None, 'group'),
        Member('ACC', _ACC, 9, 0, 1, 'segment'),
        Member('DG1', _DG1, 10, 0, None, 'segment'),
        Member('DRG', _DRG, 11, 0, None, 'segment'),
        Member('AL1', _AL1, 12, 0, None, 'segment'),
        Member('PROCEDURE', _REF_I12_PROCEDURE, 13, 0, None, 'group'),
        Member('OBSERVATION', _REF_I12_OBSERVATION, 14, 0, None, 'group'),
        Member('PATIENT_VISIT', _REF_I12_PATIENT_VISIT, 15, 0, 1, 'group'),
        Member('NTE', _NTE, 16, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('RF1', _RF1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('AUTHORIZATION_CONTACT', _REF_I12_AUTHORIZATION_CONTACT, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('PROVIDER', _REF_I12_PROVIDER, 4, 1, None, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('PID', _PID, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NK1', _NK1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('GT1', _GT1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('INSURANCE', _REF_I12_INSURANCE, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, 1, member=Member('ACC', _ACC, 9, 0, 1, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('DG1', _DG1, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('DRG', _DRG, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('AL1', _AL1, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('PROCEDURE', _REF_I12_PROCEDURE, 13, 0, None, 'group')),
            Particle('member', (1, 14), 0, None, member=Member('OBSERVATION', _REF_I12_OBSERVATION, 14, 0, None, 'group')),
            Particle('member', (1, 15), 0, 1, member=Member('PATIENT_VISIT', _REF_I12_PATIENT_VISIT, 15, 0, 1, 'group')),
            Particle('member', (1, 16), 0, None, member=Member('NTE', _NTE, 16, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    RF1: Optional[_RF1] = Field(
        default=None,
        title="RF1",
        description="Referral Infomation",
    )

    AUTHORIZATION_CONTACT: Optional[_REF_I12_AUTHORIZATION_CONTACT] = Field(
        default=None,
        title="AUTHORIZATION_CONTACT",
    )

    PROVIDER: List[_REF_I12_PROVIDER] = Field(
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

    INSURANCE: Optional[List[_REF_I12_INSURANCE]] = Field(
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

    PROCEDURE: Optional[List[_REF_I12_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    OBSERVATION: Optional[List[_REF_I12_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    PATIENT_VISIT: Optional[_REF_I12_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
