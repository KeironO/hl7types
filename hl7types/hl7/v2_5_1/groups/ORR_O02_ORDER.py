"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORR_O02.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.NTE import NTE
from ..segments.ORC import ORC

from .ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP import ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP

_CTI = CTI
_NTE = NTE
_ORC = ORC
_ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP = ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP


class ORR_O02_ORDER(HL7Group):
    """HL7 v2 ORR_O02.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        OBRRQDRQ1RXOODSODT_SUPPGRP (ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP): required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'ORR_O02.ORDER'
    version = '2.5.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('OBRRQDRQ1RXOODSODT_SUPPGRP', _ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP, 2, 1, 1, 'group'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('CTI', _CTI, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBRRQDRQ1RXOODSODT_SUPPGRP', _ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP, 2, 1, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('CTI', _CTI, 4, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    OBRRQDRQ1RXOODSODT_SUPPGRP: _ORR_O02_OBRRQDRQ1RXOODSODT_SUPPGRP = Field(
        title="OBRRQDRQ1RXOODSODT_SUPPGRP",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
