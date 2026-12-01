"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OPL_O37.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.CTI import CTI
from ..segments.FT1 import FT1
from ..segments.NK1 import NK1

from .OPL_O37_PATIENT import OPL_O37_PATIENT
from .OPL_O37_PRIOR_RESULT import OPL_O37_PRIOR_RESULT
from .OPL_O37_SPECIMEN import OPL_O37_SPECIMEN

_BLG = BLG
_CTI = CTI
_FT1 = FT1
_NK1 = NK1
_OPL_O37_PATIENT = OPL_O37_PATIENT
_OPL_O37_PRIOR_RESULT = OPL_O37_PRIOR_RESULT
_OPL_O37_SPECIMEN = OPL_O37_SPECIMEN


class OPL_O37_ORDER(HL7Group):
    """HL7 v2 OPL_O37.ORDER group.

    Attributes:
        NK1 (List[NK1]): Next of Kin / Associated Parties, required
        PATIENT (Optional[OPL_O37_PATIENT]): optional
        SPECIMEN (List[OPL_O37_SPECIMEN]): required
        PRIOR_RESULT (Optional[OPL_O37_PRIOR_RESULT]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OPL_O37.ORDER'
    version = '2.7.1'
    declared_members = (
        Member('NK1', _NK1, 1, 1, None, 'segment'),
        Member('PATIENT', _OPL_O37_PATIENT, 2, 0, 1, 'group'),
        Member('SPECIMEN', _OPL_O37_SPECIMEN, 3, 1, None, 'group'),
        Member('PRIOR_RESULT', _OPL_O37_PRIOR_RESULT, 4, 0, 1, 'group'),
        Member('FT1', _FT1, 5, 0, None, 'segment'),
        Member('CTI', _CTI, 6, 0, None, 'segment'),
        Member('BLG', _BLG, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NK1', _NK1, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT', _OPL_O37_PATIENT, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('SPECIMEN', _OPL_O37_SPECIMEN, 3, 1, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('PRIOR_RESULT', _OPL_O37_PRIOR_RESULT, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('FT1', _FT1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('CTI', _CTI, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('BLG', _BLG, 7, 0, 1, 'segment')),
        )),
    )

    NK1: List[_NK1] = Field(
        min_length=1,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PATIENT: Optional[_OPL_O37_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    SPECIMEN: List[_OPL_O37_SPECIMEN] = Field(
        min_length=1,
        title="SPECIMEN",
    )

    PRIOR_RESULT: Optional[_OPL_O37_PRIOR_RESULT] = Field(
        default=None,
        title="PRIOR_RESULT",
    )

    FT1: Optional[List[_FT1]] = Field(
        default=None,
        title="FT1",
        description="Financial Transaction",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="Billing",
    )

    model_config = ConfigDict(populate_by_name=True)
