"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ORL_O22.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.ROL import ROL

from .ORL_O22_SPECIMEN import ORL_O22_SPECIMEN

_OBR = OBR
_ORL_O22_SPECIMEN = ORL_O22_SPECIMEN
_ROL = ROL


class ORL_O22_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 ORL_O22.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
        ROL (Optional[List[ROL]]): Role, optional
        SPECIMEN (Optional[List[ORL_O22_SPECIMEN]]): optional
    """

    group_name = 'ORL_O22.OBSERVATION_REQUEST'
    version = '2.6'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('ROL', _ROL, 2, 0, None, 'segment'),
        Member('SPECIMEN', _ORL_O22_SPECIMEN, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ROL', _ROL, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SPECIMEN', _ORL_O22_SPECIMEN, 3, 0, None, 'group')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    SPECIMEN: Optional[List[_ORL_O22_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
