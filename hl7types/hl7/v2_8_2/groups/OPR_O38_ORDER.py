"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPR_O38.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.NK1 import NK1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .OPR_O38_SPECIMEN import OPR_O38_SPECIMEN

_ARV = ARV
_NK1 = NK1
_OPR_O38_SPECIMEN = OPR_O38_SPECIMEN
_PID = PID
_PRT = PRT


class OPR_O38_ORDER(HL7Group):
    """HL7 v2 OPR_O38.ORDER group.

    Attributes:
        NK1 (List[NK1]): Next of Kin / Associated Parties, required
        PID (Optional[PID]): Patient Identification, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        SPECIMEN (Optional[List[OPR_O38_SPECIMEN]]): optional
    """

    group_name = 'OPR_O38.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('NK1', _NK1, 1, 1, None, 'segment'),
        Member('PID', _PID, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ARV', _ARV, 4, 0, None, 'segment'),
        Member('SPECIMEN', _OPR_O38_SPECIMEN, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NK1', _NK1, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PID', _PID, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ARV', _ARV, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('SPECIMEN', _OPR_O38_SPECIMEN, 5, 0, None, 'group')),
        )),
    )

    NK1: List[_NK1] = Field(
        min_length=1,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PID: Optional[_PID] = Field(
        default=None,
        title="PID",
        description="Patient Identification",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    SPECIMEN: Optional[List[_OPR_O38_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
