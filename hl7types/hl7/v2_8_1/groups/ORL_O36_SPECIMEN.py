"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORL_O36.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.SPM import SPM

from .ORL_O36_SPECIMEN_CONTAINER import ORL_O36_SPECIMEN_CONTAINER
from .ORL_O36_SPECIMEN_OBSERVATION import ORL_O36_SPECIMEN_OBSERVATION

_NTE = NTE
_ORL_O36_SPECIMEN_CONTAINER = ORL_O36_SPECIMEN_CONTAINER
_ORL_O36_SPECIMEN_OBSERVATION = ORL_O36_SPECIMEN_OBSERVATION
_SPM = SPM


class ORL_O36_SPECIMEN(HL7Group):
    """HL7 v2 ORL_O36.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_OBSERVATION (Optional[List[ORL_O36_SPECIMEN_OBSERVATION]]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        SPECIMEN_CONTAINER (List[ORL_O36_SPECIMEN_CONTAINER]): required
    """

    group_name = 'ORL_O36.SPECIMEN'
    version = '2.8.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_OBSERVATION', _ORL_O36_SPECIMEN_OBSERVATION, 2, 0, None, 'group'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('SPECIMEN_CONTAINER', _ORL_O36_SPECIMEN_CONTAINER, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_OBSERVATION', _ORL_O36_SPECIMEN_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('SPECIMEN_CONTAINER', _ORL_O36_SPECIMEN_CONTAINER, 4, 1, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_OBSERVATION: Optional[List[_ORL_O36_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    SPECIMEN_CONTAINER: List[_ORL_O36_SPECIMEN_CONTAINER] = Field(
        min_length=1,
        title="SPECIMEN_CONTAINER",
    )

    model_config = ConfigDict(populate_by_name=True)
