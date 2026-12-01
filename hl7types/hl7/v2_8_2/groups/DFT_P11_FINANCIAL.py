"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DFT_P11.FINANCIAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.FT1 import FT1
from ..segments.GT1 import GT1

from .DFT_P11_FINANCIAL_COMMON_ORDER import DFT_P11_FINANCIAL_COMMON_ORDER
from .DFT_P11_FINANCIAL_INSURANCE import DFT_P11_FINANCIAL_INSURANCE
from .DFT_P11_FINANCIAL_PROCEDURE import DFT_P11_FINANCIAL_PROCEDURE

_DFT_P11_FINANCIAL_COMMON_ORDER = DFT_P11_FINANCIAL_COMMON_ORDER
_DFT_P11_FINANCIAL_INSURANCE = DFT_P11_FINANCIAL_INSURANCE
_DFT_P11_FINANCIAL_PROCEDURE = DFT_P11_FINANCIAL_PROCEDURE
_DG1 = DG1
_DRG = DRG
_FT1 = FT1
_GT1 = GT1


class DFT_P11_FINANCIAL(HL7Group):
    """HL7 v2 DFT_P11.FINANCIAL group.

    Attributes:
        FT1 (FT1): Financial Transaction, required
        FINANCIAL_PROCEDURE (Optional[List[DFT_P11_FINANCIAL_PROCEDURE]]): optional
        FINANCIAL_COMMON_ORDER (Optional[List[DFT_P11_FINANCIAL_COMMON_ORDER]]): optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        GT1 (Optional[List[GT1]]): Guarantor, optional
        FINANCIAL_INSURANCE (Optional[List[DFT_P11_FINANCIAL_INSURANCE]]): optional
    """

    group_name = 'DFT_P11.FINANCIAL'
    version = '2.8.2'
    declared_members = (
        Member('FT1', _FT1, 1, 1, 1, 'segment'),
        Member('FINANCIAL_PROCEDURE', _DFT_P11_FINANCIAL_PROCEDURE, 2, 0, None, 'group'),
        Member('FINANCIAL_COMMON_ORDER', _DFT_P11_FINANCIAL_COMMON_ORDER, 3, 0, None, 'group'),
        Member('DG1', _DG1, 4, 0, None, 'segment'),
        Member('DRG', _DRG, 5, 0, 1, 'segment'),
        Member('GT1', _GT1, 6, 0, None, 'segment'),
        Member('FINANCIAL_INSURANCE', _DFT_P11_FINANCIAL_INSURANCE, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('FT1', _FT1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('FINANCIAL_PROCEDURE', _DFT_P11_FINANCIAL_PROCEDURE, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('FINANCIAL_COMMON_ORDER', _DFT_P11_FINANCIAL_COMMON_ORDER, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('DG1', _DG1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('DRG', _DRG, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('GT1', _GT1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('FINANCIAL_INSURANCE', _DFT_P11_FINANCIAL_INSURANCE, 7, 0, None, 'group')),
        )),
    )

    FT1: _FT1 = Field(
        title="FT1",
        description="Financial Transaction",
    )

    FINANCIAL_PROCEDURE: Optional[List[_DFT_P11_FINANCIAL_PROCEDURE]] = Field(
        default=None,
        title="FINANCIAL_PROCEDURE",
    )

    FINANCIAL_COMMON_ORDER: Optional[List[_DFT_P11_FINANCIAL_COMMON_ORDER]] = Field(
        default=None,
        title="FINANCIAL_COMMON_ORDER",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    DRG: Optional[_DRG] = Field(
        default=None,
        title="DRG",
        description="Diagnosis Related Group",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    FINANCIAL_INSURANCE: Optional[List[_DFT_P11_FINANCIAL_INSURANCE]] = Field(
        default=None,
        title="FINANCIAL_INSURANCE",
    )

    model_config = ConfigDict(populate_by_name=True)
