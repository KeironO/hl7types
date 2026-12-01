"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OML_O33.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SAC import SAC
from ..segments.SPM import SPM

from .OML_O33_ORDER import OML_O33_ORDER
from .OML_O33_SPECIMEN_OBSERVATION import OML_O33_SPECIMEN_OBSERVATION

_OML_O33_ORDER = OML_O33_ORDER
_OML_O33_SPECIMEN_OBSERVATION = OML_O33_SPECIMEN_OBSERVATION
_SAC = SAC
_SPM = SPM


class OML_O33_SPECIMEN(HL7Group):
    """HL7 v2 OML_O33.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_OBSERVATION (Optional[List[OML_O33_SPECIMEN_OBSERVATION]]): optional
        SAC (Optional[List[SAC]]): Specimen Container detail, optional
        ORDER (List[OML_O33_ORDER]): required
    """

    group_name = 'OML_O33.SPECIMEN'
    version = '2.8.2'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_OBSERVATION', _OML_O33_SPECIMEN_OBSERVATION, 2, 0, None, 'group'),
        Member('SAC', _SAC, 3, 0, None, 'segment'),
        Member('ORDER', _OML_O33_ORDER, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_OBSERVATION', _OML_O33_SPECIMEN_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('SAC', _SAC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('ORDER', _OML_O33_ORDER, 4, 1, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_OBSERVATION: Optional[List[_OML_O33_SPECIMEN_OBSERVATION]] = Field(
        default=None,
        title="SPECIMEN_OBSERVATION",
    )

    SAC: Optional[List[_SAC]] = Field(
        default=None,
        title="SAC",
        description="Specimen Container detail",
    )

    ORDER: List[_OML_O33_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
