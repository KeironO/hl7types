"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OPU_R25.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM

from .OPU_R25_CONTAINER import OPU_R25_CONTAINER
from .OPU_R25_ORDER import OPU_R25_ORDER
from .OPU_R25_SPECIMEN_OBSERVATION import OPU_R25_SPECIMEN_OBSERVATION

_OPU_R25_CONTAINER = OPU_R25_CONTAINER
_OPU_R25_ORDER = OPU_R25_ORDER
_OPU_R25_SPECIMEN_OBSERVATION = OPU_R25_SPECIMEN_OBSERVATION
_SPM = SPM


class OPU_R25_SPECIMEN(HL7Group):
    """HL7 v2 OPU_R25.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_OBSERVATION (Optional[List[OPU_R25_SPECIMEN_OBSERVATION]]): optional
        CONTAINER (Optional[List[OPU_R25_CONTAINER]]): optional
        ORDER (List[OPU_R25_ORDER]): required
    """

    group_name = 'OPU_R25.SPECIMEN'
    version = '2.7.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_OBSERVATION', _OPU_R25_SPECIMEN_OBSERVATION, 2, 0, None, 'group'),
        Member('CONTAINER', _OPU_R25_CONTAINER, 3, 0, None, 'group'),
        Member('ORDER', _OPU_R25_ORDER, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_OBSERVATION', _OPU_R25_SPECIMEN_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('CONTAINER', _OPU_R25_CONTAINER, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('ORDER', _OPU_R25_ORDER, 4, 1, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_OBSERVATION: Optional[List[_OPU_R25_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    CONTAINER: Optional[List[_OPU_R25_CONTAINER]] = Field(
        default=None,
        title="CONTAINER",
    )

    ORDER: List[_OPU_R25_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
