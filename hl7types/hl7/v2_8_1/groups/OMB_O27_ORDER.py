"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMB_O27.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.BPO import BPO
from ..segments.DG1 import DG1
from ..segments.FT1 import FT1
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.SPM import SPM

from .OMB_O27_OBSERVATION import OMB_O27_OBSERVATION
from .OMB_O27_TIMING import OMB_O27_TIMING

_BLG = BLG
_BPO = BPO
_DG1 = DG1
_FT1 = FT1
_NTE = NTE
_OMB_O27_OBSERVATION = OMB_O27_OBSERVATION
_OMB_O27_TIMING = OMB_O27_TIMING
_ORC = ORC
_PRT = PRT
_SPM = SPM


class OMB_O27_ORDER(HL7Group):
    """HL7 v2 OMB_O27.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[OMB_O27_TIMING]]): optional
        BPO (BPO): Blood product order, required
        SPM (Optional[SPM]): Specimen, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        OBSERVATION (Optional[List[OMB_O27_OBSERVATION]]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OMB_O27.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _OMB_O27_TIMING, 3, 0, None, 'group'),
        Member('BPO', _BPO, 4, 1, 1, 'segment'),
        Member('SPM', _SPM, 5, 0, 1, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
        Member('DG1', _DG1, 7, 0, None, 'segment'),
        Member('OBSERVATION', _OMB_O27_OBSERVATION, 8, 0, None, 'group'),
        Member('FT1', _FT1, 9, 0, None, 'segment'),
        Member('BLG', _BLG, 10, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _OMB_O27_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('BPO', _BPO, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('SPM', _SPM, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('DG1', _DG1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('OBSERVATION', _OMB_O27_OBSERVATION, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, None, member=Member('FT1', _FT1, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, 1, member=Member('BLG', _BLG, 10, 0, 1, 'segment')),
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

    TIMING: Optional[List[_OMB_O27_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    BPO: _BPO = Field(
        title="BPO",
        description="Blood product order",
    )

    SPM: Optional[_SPM] = Field(
        default=None,
        title="SPM",
        description="Specimen",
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

    OBSERVATION: Optional[List[_OMB_O27_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    FT1: Optional[List[_FT1]] = Field(
        default=None,
        title="FT1",
        description="Financial Transaction",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="Billing",
    )

    model_config = ConfigDict(populate_by_name=True)
