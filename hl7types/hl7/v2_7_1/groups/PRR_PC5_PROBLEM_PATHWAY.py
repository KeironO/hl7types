"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: PRR_PC5.PROBLEM_PATHWAY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PTH import PTH
from ..segments.VAR import VAR

_PTH = PTH
_VAR = VAR


class PRR_PC5_PROBLEM_PATHWAY(HL7Group):
    """HL7 v2 PRR_PC5.PROBLEM_PATHWAY group.

    Attributes:
        PTH (PTH): Pathway, required
        VAR (Optional[List[VAR]]): Variance, optional
    """

    group_name = 'PRR_PC5.PROBLEM_PATHWAY'
    version = '2.7.1'
    declared_members = (
        Member('PTH', _PTH, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PTH', _PTH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
        )),
    )

    PTH: _PTH = Field(
        title="PTH",
        description="Pathway",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    model_config = ConfigDict(populate_by_name=True)
