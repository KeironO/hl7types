"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DFT_P11.FINANCIAL_COMMON_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .DFT_P11_FINANCIAL_OBSERVATION import DFT_P11_FINANCIAL_OBSERVATION
from .DFT_P11_FINANCIAL_ORDER import DFT_P11_FINANCIAL_ORDER
from .DFT_P11_FINANCIAL_TIMING_QUANTITY import DFT_P11_FINANCIAL_TIMING_QUANTITY

_DFT_P11_FINANCIAL_OBSERVATION = DFT_P11_FINANCIAL_OBSERVATION
_DFT_P11_FINANCIAL_ORDER = DFT_P11_FINANCIAL_ORDER
_DFT_P11_FINANCIAL_TIMING_QUANTITY = DFT_P11_FINANCIAL_TIMING_QUANTITY
_ORC = ORC


class DFT_P11_FINANCIAL_COMMON_ORDER(HL7Group):
    """HL7 v2 DFT_P11.FINANCIAL_COMMON_ORDER group.

    Attributes:
        ORC (Optional[ORC]): Common Order, optional
        FINANCIAL_TIMING_QUANTITY (Optional[List[DFT_P11_FINANCIAL_TIMING_QUANTITY]]): optional
        FINANCIAL_ORDER (Optional[DFT_P11_FINANCIAL_ORDER]): optional
        FINANCIAL_OBSERVATION (Optional[List[DFT_P11_FINANCIAL_OBSERVATION]]): optional
    """

    group_name = 'DFT_P11.FINANCIAL_COMMON_ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('FINANCIAL_TIMING_QUANTITY', _DFT_P11_FINANCIAL_TIMING_QUANTITY, 2, 0, None, 'group'),
        Member('FINANCIAL_ORDER', _DFT_P11_FINANCIAL_ORDER, 3, 0, 1, 'group'),
        Member('FINANCIAL_OBSERVATION', _DFT_P11_FINANCIAL_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('FINANCIAL_TIMING_QUANTITY', _DFT_P11_FINANCIAL_TIMING_QUANTITY, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('FINANCIAL_ORDER', _DFT_P11_FINANCIAL_ORDER, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('FINANCIAL_OBSERVATION', _DFT_P11_FINANCIAL_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="Common Order",
    )

    FINANCIAL_TIMING_QUANTITY: Optional[List[_DFT_P11_FINANCIAL_TIMING_QUANTITY]] = Field(
        default=None,
        title="FINANCIAL_TIMING_QUANTITY",
    )

    FINANCIAL_ORDER: Optional[_DFT_P11_FINANCIAL_ORDER] = Field(
        default=None,
        title="FINANCIAL_ORDER",
    )

    FINANCIAL_OBSERVATION: Optional[List[_DFT_P11_FINANCIAL_OBSERVATION]] = Field(
        default=None,
        title="FINANCIAL_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
