"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMI_O23.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.DG1 import DG1
from ..segments.IPC import IPC
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .OMI_O23_OBSERVATION import OMI_O23_OBSERVATION
from .OMI_O23_TIMING import OMI_O23_TIMING

_CTD = CTD
_DG1 = DG1
_IPC = IPC
_NTE = NTE
_OBR = OBR
_OMI_O23_OBSERVATION = OMI_O23_OBSERVATION
_OMI_O23_TIMING = OMI_O23_TIMING
_ORC = ORC
_PRT = PRT


class OMI_O23_ORDER(HL7Group):
    """HL7 v2 OMI_O23.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[OMI_O23_TIMING]]): optional
        OBR (OBR): Observation Request, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CTD (Optional[CTD]): Contact Data, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        OBSERVATION (Optional[List[OMI_O23_OBSERVATION]]): optional
        IPC (List[IPC]): Imaging Procedure Control Segment, required
    """

    group_name = 'OMI_O23.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _OMI_O23_TIMING, 3, 0, None, 'group'),
        Member('OBR', _OBR, 4, 1, 1, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('CTD', _CTD, 6, 0, 1, 'segment'),
        Member('DG1', _DG1, 7, 0, None, 'segment'),
        Member('OBSERVATION', _OMI_O23_OBSERVATION, 8, 0, None, 'group'),
        Member('IPC', _IPC, 9, 1, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _OMI_O23_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('OBR', _OBR, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('CTD', _CTD, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('DG1', _DG1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('OBSERVATION', _OMI_O23_OBSERVATION, 9, 0, None, 'group')),
            Particle('member', (1, 10), 1, None, member=Member('IPC', _IPC, 10, 1, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING: Optional[List[_OMI_O23_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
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

    OBSERVATION: Optional[List[_OMI_O23_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    IPC: List[_IPC] = Field(
        min_length=1,
        title="IPC",
        description="Imaging Procedure Control Segment",
    )

    model_config = ConfigDict(populate_by_name=True)
