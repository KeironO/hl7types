"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: SUR_P09.FACPSHPDCPSHFACPDCNTEED_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import List, Any
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.FAC import FAC
from ..segments.PSH import PSH

from .SUR_P09_FACPDCNTE_SUPPGRP import SUR_P09_FACPDCNTE_SUPPGRP
from .SUR_P09_PSHPDC_SUPPGRP import SUR_P09_PSHPDC_SUPPGRP

_FAC = FAC
_PSH = PSH
_SUR_P09_FACPDCNTE_SUPPGRP = SUR_P09_FACPDCNTE_SUPPGRP
_SUR_P09_PSHPDC_SUPPGRP = SUR_P09_PSHPDC_SUPPGRP


class SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP(HL7Group):
    """HL7 v2 SUR_P09.FACPSHPDCPSHFACPDCNTEED_SUPPGRP group.

    Attributes:
        FAC (FAC): Facility, required
        PSHPDC_SUPPGRP (List[SUR_P09_PSHPDC_SUPPGRP]): required
        PSH (PSH): Product Summary Header, required
        FACPDCNTE_SUPPGRP (List[SUR_P09_FACPDCNTE_SUPPGRP]): required
        ed (Any): Encapsulated Data (wrong segment), required
    """

    group_name = 'SUR_P09.FACPSHPDCPSHFACPDCNTEED_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('FAC', _FAC, 1, 1, 1, 'segment'),
        Member('PSHPDC_SUPPGRP', _SUR_P09_PSHPDC_SUPPGRP, 2, 1, None, 'group'),
        Member('PSH', _PSH, 3, 1, 1, 'segment'),
        Member('FACPDCNTE_SUPPGRP', _SUR_P09_FACPDCNTE_SUPPGRP, 4, 1, None, 'group'),
        Member('ed', None, 5, 1, 1, 'unresolved'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('FAC', _FAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PSHPDC_SUPPGRP', _SUR_P09_PSHPDC_SUPPGRP, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('PSH', _PSH, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('FACPDCNTE_SUPPGRP', _SUR_P09_FACPDCNTE_SUPPGRP, 4, 1, None, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('ed', None, 5, 1, 1, 'unresolved')),
        )),
    )

    FAC: _FAC = Field(
        title="FAC",
        description="Facility",
    )

    PSHPDC_SUPPGRP: List[_SUR_P09_PSHPDC_SUPPGRP] = Field(
        min_length=1,
        title="PSHPDC_SUPPGRP",
    )

    PSH: _PSH = Field(
        title="PSH",
        description="Product Summary Header",
    )

    FACPDCNTE_SUPPGRP: List[_SUR_P09_FACPDCNTE_SUPPGRP] = Field(
        min_length=1,
        title="FACPDCNTE_SUPPGRP",
    )

    ed: Any

    model_config = ConfigDict(populate_by_name=True)
