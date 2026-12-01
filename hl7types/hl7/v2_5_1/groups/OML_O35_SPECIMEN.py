"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OML_O35.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.SPM import SPM

from .OML_O35_SPECIMEN_CONTAINER import OML_O35_SPECIMEN_CONTAINER

_OBX = OBX
_OML_O35_SPECIMEN_CONTAINER = OML_O35_SPECIMEN_CONTAINER
_SPM = SPM


class OML_O35_SPECIMEN(HL7Group):
    """HL7 v2 OML_O35.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        OBX (Optional[List[OBX]]): Observation/Result, optional
        SPECIMEN_CONTAINER (List[OML_O35_SPECIMEN_CONTAINER]): required
    """

    group_name = 'OML_O35.SPECIMEN'
    version = '2.5.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('OBX', _OBX, 2, 0, None, 'segment'),
        Member('SPECIMEN_CONTAINER', _OML_O35_SPECIMEN_CONTAINER, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OBX', _OBX, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('SPECIMEN_CONTAINER', _OML_O35_SPECIMEN_CONTAINER, 3, 1, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    SPECIMEN_CONTAINER: List[_OML_O35_SPECIMEN_CONTAINER] = Field(
        min_length=1,
        title="SPECIMEN_CONTAINER",
    )

    model_config = ConfigDict(populate_by_name=True)
