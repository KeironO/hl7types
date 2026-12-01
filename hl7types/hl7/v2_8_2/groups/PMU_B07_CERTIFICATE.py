"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PMU_B07.CERTIFICATE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CER import CER
from ..segments.PRT import PRT
from ..segments.ROL import ROL

_CER = CER
_PRT = PRT
_ROL = ROL


class PMU_B07_CERTIFICATE(HL7Group):
    """HL7 v2 PMU_B07.CERTIFICATE group.

    Attributes:
        CER (CER): Certificate Detail, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
    """

    group_name = 'PMU_B07.CERTIFICATE'
    version = '2.8.2'
    declared_members = (
        Member('CER', _CER, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ROL', _ROL, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CER', _CER, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROL', _ROL, 3, 0, None, 'segment')),
        )),
    )

    CER: _CER = Field(
        title="CER",
        description="Certificate Detail",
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

    model_config = ConfigDict(populate_by_name=True)
