"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OPL_O37.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM

from .OPL_O37_CONTAINER import OPL_O37_CONTAINER
from .OPL_O37_OBSERVATION_REQUEST import OPL_O37_OBSERVATION_REQUEST
from .OPL_O37_SPECIMEN_OBSERVATION import OPL_O37_SPECIMEN_OBSERVATION

_OPL_O37_CONTAINER = OPL_O37_CONTAINER
_OPL_O37_OBSERVATION_REQUEST = OPL_O37_OBSERVATION_REQUEST
_OPL_O37_SPECIMEN_OBSERVATION = OPL_O37_SPECIMEN_OBSERVATION
_SPM = SPM


class OPL_O37_SPECIMEN(HL7Group):
    """HL7 v2 OPL_O37.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_OBSERVATION (Optional[List[OPL_O37_SPECIMEN_OBSERVATION]]): optional
        CONTAINER (Optional[List[OPL_O37_CONTAINER]]): optional
        OBSERVATION_REQUEST (List[OPL_O37_OBSERVATION_REQUEST]): required
    """

    group_name = 'OPL_O37.SPECIMEN'
    version = '2.7.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_OBSERVATION', _OPL_O37_SPECIMEN_OBSERVATION, 2, 0, None, 'group'),
        Member('CONTAINER', _OPL_O37_CONTAINER, 3, 0, None, 'group'),
        Member('OBSERVATION_REQUEST', _OPL_O37_OBSERVATION_REQUEST, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_OBSERVATION', _OPL_O37_SPECIMEN_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('CONTAINER', _OPL_O37_CONTAINER, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('OBSERVATION_REQUEST', _OPL_O37_OBSERVATION_REQUEST, 4, 1, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_OBSERVATION: Optional[List[_OPL_O37_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    CONTAINER: Optional[List[_OPL_O37_CONTAINER]] = Field(
        default=None,
        title="CONTAINER",
    )

    OBSERVATION_REQUEST: List[_OPL_O37_OBSERVATION_REQUEST] = Field(
        min_length=1,
        title="OBSERVATION_REQUEST",
    )

    model_config = ConfigDict(populate_by_name=True)
