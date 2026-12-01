"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OML_O21.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.DG1 import DG1
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.PRT import PRT
from ..segments.SGH import SGH
from ..segments.SGT import SGT
from ..segments.TCD import TCD

from .OML_O21_OBSERVATION import OML_O21_OBSERVATION
from .OML_O21_PRIOR_RESULT import OML_O21_PRIOR_RESULT
from .OML_O21_SPECIMEN import OML_O21_SPECIMEN

_CTD = CTD
_DG1 = DG1
_NTE = NTE
_OBR = OBR
_OML_O21_OBSERVATION = OML_O21_OBSERVATION
_OML_O21_PRIOR_RESULT = OML_O21_PRIOR_RESULT
_OML_O21_SPECIMEN = OML_O21_SPECIMEN
_PRT = PRT
_SGH = SGH
_SGT = SGT
_TCD = TCD


class OML_O21_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 OML_O21.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
        TCD (Optional[TCD]): Test Code Detail, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        CTD (Optional[CTD]): Contact Data, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        OBSERVATION (Optional[List[OML_O21_OBSERVATION]]): optional
        SPECIMEN (Optional[List[OML_O21_SPECIMEN]]): optional
        SGH (Optional[SGH]): Segment Group Header, optional
        PRIOR_RESULT (Optional[List[OML_O21_PRIOR_RESULT]]): optional
        SGT (Optional[SGT]): Segment Group Trailer, optional
    """

    group_name = 'OML_O21.OBSERVATION_REQUEST'
    version = '2.8.2'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('TCD', _TCD, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('PRT', _PRT, 4, 0, None, 'segment'),
        Member('CTD', _CTD, 5, 0, 1, 'segment'),
        Member('DG1', _DG1, 6, 0, None, 'segment'),
        Member('OBSERVATION', _OML_O21_OBSERVATION, 7, 0, None, 'group'),
        Member('SPECIMEN', _OML_O21_SPECIMEN, 8, 0, None, 'group'),
        Member('SGH', _SGH, 9, 0, 1, 'segment'),
        Member('PRIOR_RESULT', _OML_O21_PRIOR_RESULT, 10, 0, None, 'group'),
        Member('SGT', _SGT, 11, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('TCD', _TCD, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRT', _PRT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('CTD', _CTD, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('DG1', _DG1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('OBSERVATION', _OML_O21_OBSERVATION, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('SPECIMEN', _OML_O21_SPECIMEN, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, 1, member=Member('SGH', _SGH, 9, 0, 1, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('PRIOR_RESULT', _OML_O21_PRIOR_RESULT, 10, 0, None, 'group')),
            Particle('member', (1, 11), 0, 1, member=Member('SGT', _SGT, 11, 0, 1, 'segment')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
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

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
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

    SPECIMEN: Optional[List[_OML_O21_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    SGH: Optional[_SGH] = Field(
        default=None,
        title="SGH",
        description="Segment Group Header",
    )

    PRIOR_RESULT: Optional[List[_OML_O21_PRIOR_RESULT]] = Field(
        default=None,
        title="PRIOR_RESULT",
    )

    SGT: Optional[_SGT] = Field(
        default=None,
        title="SGT",
        description="Segment Group Trailer",
    )

    model_config = ConfigDict(populate_by_name=True)
