"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: SUR_P09
Type: Message
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH

from ..groups.SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP import SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP

_MSH = MSH
_SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP = SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP


class SUR_P09(HL7Message):
    """SUR - Summary product experience report (S7.11.2).

    Attributes:
        MSH (MSH): Message Header, required
        FACPSHPDCPSHFACPDCNTEED_SUPPGRP (List[SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP]): required
    """

    structure_id = 'SUR_P09'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('FACPSHPDCPSHFACPDCNTEED_SUPPGRP', _SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('FACPSHPDCPSHFACPDCNTEED_SUPPGRP', _SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP, 2, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    FACPSHPDCPSHFACPDCNTEED_SUPPGRP: List[_SUR_P09_FACPSHPDCPSHFACPDCNTEED_SUPPGRP] = Field(
        min_length=1,
        title="FACPSHPDCPSHFACPDCNTEED_SUPPGRP",
    )

    model_config = ConfigDict(populate_by_name=True)
