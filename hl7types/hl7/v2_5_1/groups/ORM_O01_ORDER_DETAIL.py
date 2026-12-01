"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORM_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.DG1 import DG1
from ..segments.NTE import NTE

from .ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP import ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP
from .ORM_O01_OBSERVATION import ORM_O01_OBSERVATION

_CTD = CTD
_DG1 = DG1
_NTE = NTE
_ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP = ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP
_ORM_O01_OBSERVATION = ORM_O01_OBSERVATION


class ORM_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 ORM_O01.ORDER_DETAIL group.

    Attributes:
        OBRRQDRQ1RXOODSODT_SUPPGRP (ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP): required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CTD (Optional[CTD]): Contact Data, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        OBSERVATION (Optional[List[ORM_O01_OBSERVATION]]): optional
    """

    group_name = 'ORM_O01.ORDER_DETAIL'
    version = '2.5.1'
    declared_members = (
        Member('OBRRQDRQ1RXOODSODT_SUPPGRP', _ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('CTD', _CTD, 3, 0, 1, 'segment'),
        Member('DG1', _DG1, 4, 0, None, 'segment'),
        Member('OBSERVATION', _ORM_O01_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBRRQDRQ1RXOODSODT_SUPPGRP', _ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('CTD', _CTD, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('DG1', _DG1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('OBSERVATION', _ORM_O01_OBSERVATION, 5, 0, None, 'group')),
        )),
    )

    OBRRQDRQ1RXOODSODT_SUPPGRP: _ORM_O01_OBRRQDRQ1RXOODSODT_SUPPGRP = Field(
        title="OBRRQDRQ1RXOODSODT_SUPPGRP",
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

    OBSERVATION: Optional[List[_ORM_O01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
