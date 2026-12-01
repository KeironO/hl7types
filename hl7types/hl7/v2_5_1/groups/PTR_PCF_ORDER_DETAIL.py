"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: PTR_PCF.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PTR_PCF_OBR_SUPPGRP import PTR_PCF_OBR_SUPPGRP
from .PTR_PCF_ORDER_OBSERVATION import PTR_PCF_ORDER_OBSERVATION

_NTE = NTE
_PTR_PCF_OBR_SUPPGRP = PTR_PCF_OBR_SUPPGRP
_PTR_PCF_ORDER_OBSERVATION = PTR_PCF_ORDER_OBSERVATION
_VAR = VAR


class PTR_PCF_ORDER_DETAIL(HL7Group):
    """HL7 v2 PTR_PCF.ORDER_DETAIL group.

    Attributes:
        OBR_SUPPGRP (PTR_PCF_OBR_SUPPGRP): required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        VAR (Optional[List[VAR]]): Variance, optional
        ORDER_OBSERVATION (Optional[List[PTR_PCF_ORDER_OBSERVATION]]): optional
    """

    group_name = 'PTR_PCF.ORDER_DETAIL'
    version = '2.5.1'
    declared_members = (
        Member('OBR_SUPPGRP', _PTR_PCF_OBR_SUPPGRP, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('ORDER_OBSERVATION', _PTR_PCF_ORDER_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR_SUPPGRP', _PTR_PCF_OBR_SUPPGRP, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ORDER_OBSERVATION', _PTR_PCF_ORDER_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    OBR_SUPPGRP: _PTR_PCF_OBR_SUPPGRP = Field(
        title="OBR_SUPPGRP",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    ORDER_OBSERVATION: Optional[List[_PTR_PCF_ORDER_OBSERVATION]] = Field(
        default=None,
        title="ORDER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
