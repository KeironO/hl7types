"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EHC_E13.REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.NTE import NTE
from ..segments.OBR import OBR

from .EHC_E13_RESPONSE import EHC_E13_RESPONSE

_CTD = CTD
_EHC_E13_RESPONSE = EHC_E13_RESPONSE
_NTE = NTE
_OBR = OBR


class EHC_E13_REQUEST(HL7Group):
    """HL7 v2 EHC_E13.REQUEST group.

    Attributes:
        CTD (Optional[CTD]): Contact Data, optional
        OBR (OBR): Observation Request, required
        NTE (Optional[NTE]): Notes and Comments, optional
        RESPONSE (List[EHC_E13_RESPONSE]): required
    """

    group_name = 'EHC_E13.REQUEST'
    version = '2.7.1'
    declared_members = (
        Member('CTD', _CTD, 1, 0, 1, 'segment'),
        Member('OBR', _OBR, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, 1, 'segment'),
        Member('RESPONSE', _EHC_E13_RESPONSE, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CTD', _CTD, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBR', _OBR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('NTE', _NTE, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('RESPONSE', _EHC_E13_RESPONSE, 4, 1, None, 'group')),
        )),
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[_NTE] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    RESPONSE: List[_EHC_E13_RESPONSE] = Field(
        min_length=1,
        title="RESPONSE",
    )

    model_config = ConfigDict(populate_by_name=True)
