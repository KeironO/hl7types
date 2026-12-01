"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: DFT_P03.FINANCIAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.FT1 import FT1
from ..segments.NTE import NTE
from ..segments.PRT import PRT
from ..segments.ROL import ROL

from .DFT_P03_FINANCIAL_COMMON_ORDER import DFT_P03_FINANCIAL_COMMON_ORDER
from .DFT_P03_FINANCIAL_PROCEDURE import DFT_P03_FINANCIAL_PROCEDURE

_DFT_P03_FINANCIAL_COMMON_ORDER = DFT_P03_FINANCIAL_COMMON_ORDER
_DFT_P03_FINANCIAL_PROCEDURE = DFT_P03_FINANCIAL_PROCEDURE
_FT1 = FT1
_NTE = NTE
_PRT = PRT
_ROL = ROL


class DFT_P03_FINANCIAL(HL7Group):
    """HL7 v2 DFT_P03.FINANCIAL group.

    Attributes:
        FT1 (FT1): Financial Transaction, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
        NTE (Optional[NTE]): Notes and Comments, optional
        FINANCIAL_PROCEDURE (Optional[List[DFT_P03_FINANCIAL_PROCEDURE]]): optional
        FINANCIAL_COMMON_ORDER (Optional[List[DFT_P03_FINANCIAL_COMMON_ORDER]]): optional
    """

    group_name = 'DFT_P03.FINANCIAL'
    version = '2.8.1'
    declared_members = (
        Member('FT1', _FT1, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ROL', _ROL, 3, 0, None, 'segment'),
        Member('NTE', _NTE, 4, 0, 1, 'segment'),
        Member('FINANCIAL_PROCEDURE', _DFT_P03_FINANCIAL_PROCEDURE, 5, 0, None, 'group'),
        Member('FINANCIAL_COMMON_ORDER', _DFT_P03_FINANCIAL_COMMON_ORDER, 6, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('FT1', _FT1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROL', _ROL, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('NTE', _NTE, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('FINANCIAL_PROCEDURE', _DFT_P03_FINANCIAL_PROCEDURE, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('FINANCIAL_COMMON_ORDER', _DFT_P03_FINANCIAL_COMMON_ORDER, 6, 0, None, 'group')),
        )),
    )

    FT1: _FT1 = Field(
        title="FT1",
        description="Financial Transaction",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    NTE: Optional[_NTE] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    FINANCIAL_PROCEDURE: Optional[List[_DFT_P03_FINANCIAL_PROCEDURE]] = Field(
        default=None,
        title="FINANCIAL_PROCEDURE",
    )

    FINANCIAL_COMMON_ORDER: Optional[List[_DFT_P03_FINANCIAL_COMMON_ORDER]] = Field(
        default=None,
        title="FINANCIAL_COMMON_ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
