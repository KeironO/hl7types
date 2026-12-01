"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5
Class: OML_O33.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.CTI import CTI
from ..segments.FT1 import FT1
from ..segments.ORC import ORC

from .OML_O33_OBSERVATION_REQUEST import OML_O33_OBSERVATION_REQUEST
from .OML_O33_TIIMING import OML_O33_TIIMING

_BLG = BLG
_CTI = CTI
_FT1 = FT1
_OML_O33_OBSERVATION_REQUEST = OML_O33_OBSERVATION_REQUEST
_OML_O33_TIIMING = OML_O33_TIIMING
_ORC = ORC


class OML_O33_ORDER(HL7Group):
    """HL7 v2 OML_O33.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIIMING (Optional[List[OML_O33_TIIMING]]): optional
        OBSERVATION_REQUEST (Optional[OML_O33_OBSERVATION_REQUEST]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OML_O33.ORDER'
    version = '2.5'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIIMING', _OML_O33_TIIMING, 2, 0, None, 'group'),
        Member('OBSERVATION_REQUEST', _OML_O33_OBSERVATION_REQUEST, 3, 0, 1, 'group'),
        Member('FT1', _FT1, 4, 0, None, 'segment'),
        Member('CTI', _CTI, 5, 0, None, 'segment'),
        Member('BLG', _BLG, 6, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIIMING', _OML_O33_TIIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('OBSERVATION_REQUEST', _OML_O33_OBSERVATION_REQUEST, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('FT1', _FT1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('CTI', _CTI, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('BLG', _BLG, 6, 0, 1, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIIMING: Optional[List[_OML_O33_TIIMING]] = Field(
        default=None,
        title="TIIMING",
    )

    OBSERVATION_REQUEST: Optional[_OML_O33_OBSERVATION_REQUEST] = Field(
        default=None,
        title="OBSERVATION_REQUEST",
    )

    FT1: Optional[List[_FT1]] = Field(
        default=None,
        title="FT1",
        description="Financial Transaction",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="Billing",
    )

    model_config = ConfigDict(populate_by_name=True)
