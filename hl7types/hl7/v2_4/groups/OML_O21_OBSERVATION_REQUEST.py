"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: OML_O21.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.TCD import TCD

from .OML_O21_CONTAINER_2 import OML_O21_CONTAINER_2
from .OML_O21_OBSERVATION import OML_O21_OBSERVATION
from .OML_O21_PRIOR_RESULT import OML_O21_PRIOR_RESULT

_DG1 = DG1
_NTE = NTE
_OBR = OBR
_OML_O21_CONTAINER_2 = OML_O21_CONTAINER_2
_OML_O21_OBSERVATION = OML_O21_OBSERVATION
_OML_O21_PRIOR_RESULT = OML_O21_PRIOR_RESULT
_TCD = TCD


class OML_O21_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 OML_O21.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
        CONTAINER_2 (Optional[List[OML_O21_CONTAINER_2]]): optional
        TCD (Optional[TCD]): Test Code Detail, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        OBSERVATION (Optional[List[OML_O21_OBSERVATION]]): optional
        PRIOR_RESULT (Optional[List[OML_O21_PRIOR_RESULT]]): optional
    """

    group_name = 'OML_O21.OBSERVATION_REQUEST'
    version = '2.4'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('CONTAINER_2', _OML_O21_CONTAINER_2, 2, 0, None, 'group'),
        Member('TCD', _TCD, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('DG1', _DG1, 5, 0, None, 'segment'),
        Member('OBSERVATION', _OML_O21_OBSERVATION, 6, 0, None, 'group'),
        Member('PRIOR_RESULT', _OML_O21_PRIOR_RESULT, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CONTAINER_2', _OML_O21_CONTAINER_2, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('TCD', _TCD, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('DG1', _DG1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('OBSERVATION', _OML_O21_OBSERVATION, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('PRIOR_RESULT', _OML_O21_PRIOR_RESULT, 7, 0, None, 'group')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    CONTAINER_2: Optional[List[_OML_O21_CONTAINER_2]] = Field(
        default=None,
        title="CONTAINER_2",
    )

    TCD: Optional[_TCD] = Field(
        default=None,
        title="TCD",
        description="Test Code Detail",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    OBSERVATION: Optional[List[_OML_O21_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    PRIOR_RESULT: Optional[List[_OML_O21_PRIOR_RESULT]] = Field(
        default=None,
        title="PRIOR_RESULT",
    )

    model_config = ConfigDict(populate_by_name=True)
