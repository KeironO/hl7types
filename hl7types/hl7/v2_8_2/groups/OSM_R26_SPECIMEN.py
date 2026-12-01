"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OSM_R26.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.SPM import SPM

from .OSM_R26_CONTAINER import OSM_R26_CONTAINER
from .OSM_R26_SPECIMEN_OBSERVATION import OSM_R26_SPECIMEN_OBSERVATION
from .OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION import OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION
from .OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION import OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION

_OSM_R26_CONTAINER = OSM_R26_CONTAINER
_OSM_R26_SPECIMEN_OBSERVATION = OSM_R26_SPECIMEN_OBSERVATION
_OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION = OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION
_OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION = OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION
_PRT = PRT
_SPM = SPM


class OSM_R26_SPECIMEN(HL7Group):
    """HL7 v2 OSM_R26.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        SPECIMEN_OBSERVATION (Optional[List[OSM_R26_SPECIMEN_OBSERVATION]]): optional
        CONTAINER (Optional[List[OSM_R26_CONTAINER]]): optional
        SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION (Optional[OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION]): optional
        SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION (Optional[OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION]): optional
    """

    group_name = 'OSM_R26.SPECIMEN'
    version = '2.8.2'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('SPECIMEN_OBSERVATION', _OSM_R26_SPECIMEN_OBSERVATION, 3, 0, None, 'group'),
        Member('CONTAINER', _OSM_R26_CONTAINER, 4, 0, None, 'group'),
        Member('SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION', _OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION, 5, 0, 1, 'group'),
        Member('SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION', _OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION, 6, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SPECIMEN_OBSERVATION', _OSM_R26_SPECIMEN_OBSERVATION, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('CONTAINER', _OSM_R26_CONTAINER, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION', _OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 0, 1, member=Member('SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION', _OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION, 6, 0, 1, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    SPECIMEN_OBSERVATION: Optional[List[_OSM_R26_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    CONTAINER: Optional[List[_OSM_R26_CONTAINER]] = Field(
        default=None,
        title="CONTAINER",
    )

    SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION: Optional[_OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION] = Field(
        default=None,
        title="SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION",
    )

    SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION: Optional[_OSM_R26_SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION] = Field(
        default=None,
        title="SUBJECT_POPULATION_OR_LOCATION_IDENTIFICATION",
    )

    model_config = ConfigDict(populate_by_name=True)
