"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OUL_R24.SPMOBXSACINV_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.SPM import SPM

from .OUL_R24_CONTAINER import OUL_R24_CONTAINER

_OBX = OBX
_OUL_R24_CONTAINER = OUL_R24_CONTAINER
_SPM = SPM


class OUL_R24_SPMOBXSACINV_SUPPGRP(HL7Group):
    """HL7 v2 OUL_R24.SPMOBXSACINV_SUPPGRP group.

    Attributes:
        SPM (SPM): Specimen, required
        OBX (Optional[List[OBX]]): Observation/Result, optional
        CONTAINER (Optional[List[OUL_R24_CONTAINER]]): optional
    """

    group_name = 'OUL_R24.SPMOBXSACINV_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('OBX', _OBX, 2, 0, None, 'segment'),
        Member('CONTAINER', _OUL_R24_CONTAINER, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OBX', _OBX, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('CONTAINER', _OUL_R24_CONTAINER, 3, 0, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    CONTAINER: Optional[List[_OUL_R24_CONTAINER]] = Field(
        default=None,
        title="CONTAINER",
    )

    model_config = ConfigDict(populate_by_name=True)
