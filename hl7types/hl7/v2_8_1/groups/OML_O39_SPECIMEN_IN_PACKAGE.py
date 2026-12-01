"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OML_O39.SPECIMEN_IN_PACKAGE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM

from .OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE import OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE
from .OML_O39_SPECIMEN_OBSERVATION import OML_O39_SPECIMEN_OBSERVATION

_OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE = OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE
_OML_O39_SPECIMEN_OBSERVATION = OML_O39_SPECIMEN_OBSERVATION
_SPM = SPM


class OML_O39_SPECIMEN_IN_PACKAGE(HL7Group):
    """HL7 v2 OML_O39.SPECIMEN_IN_PACKAGE group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_OBSERVATION (Optional[List[OML_O39_SPECIMEN_OBSERVATION]]): optional
        SPECIMEN_CONTAINER_IN_PACKAGE (Optional[List[OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE]]): optional
    """

    group_name = 'OML_O39.SPECIMEN_IN_PACKAGE'
    version = '2.8.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_OBSERVATION', _OML_O39_SPECIMEN_OBSERVATION, 2, 0, None, 'group'),
        Member('SPECIMEN_CONTAINER_IN_PACKAGE', _OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_OBSERVATION', _OML_O39_SPECIMEN_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('SPECIMEN_CONTAINER_IN_PACKAGE', _OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE, 3, 0, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_OBSERVATION: Optional[List[_OML_O39_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    SPECIMEN_CONTAINER_IN_PACKAGE: Optional[List[_OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE]] = Field(
        default=None,
        title="SPECIMEN_CONTAINER_IN_PACKAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
