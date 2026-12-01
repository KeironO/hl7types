"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OML_O21.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM

from .OML_O21_CONTAINER import OML_O21_CONTAINER
from .OML_O21_SPECIMEN_OBSERVATION import OML_O21_SPECIMEN_OBSERVATION

_OML_O21_CONTAINER = OML_O21_CONTAINER
_OML_O21_SPECIMEN_OBSERVATION = OML_O21_SPECIMEN_OBSERVATION
_SPM = SPM


class OML_O21_SPECIMEN(HL7Group):
    """HL7 v2 OML_O21.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_OBSERVATION (Optional[List[OML_O21_SPECIMEN_OBSERVATION]]): optional
        CONTAINER (Optional[List[OML_O21_CONTAINER]]): optional
    """

    group_name = 'OML_O21.SPECIMEN'
    version = '2.8.2'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_OBSERVATION', _OML_O21_SPECIMEN_OBSERVATION, 2, 0, None, 'group'),
        Member('CONTAINER', _OML_O21_CONTAINER, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_OBSERVATION', _OML_O21_SPECIMEN_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('CONTAINER', _OML_O21_CONTAINER, 3, 0, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_OBSERVATION: Optional[List[_OML_O21_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    CONTAINER: Optional[List[_OML_O21_CONTAINER]] = Field(
        default=None,
        title="CONTAINER",
    )

    model_config = ConfigDict(populate_by_name=True)
