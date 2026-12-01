"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: CSU_C09.STUDY_SCHEDULE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CSS import CSS

from .CSU_C09_ORCRXARXR_SUPPGRP import CSU_C09_ORCRXARXR_SUPPGRP
from .CSU_C09_STUDY_OBSERVATION import CSU_C09_STUDY_OBSERVATION

_CSS = CSS
_CSU_C09_ORCRXARXR_SUPPGRP = CSU_C09_ORCRXARXR_SUPPGRP
_CSU_C09_STUDY_OBSERVATION = CSU_C09_STUDY_OBSERVATION


class CSU_C09_STUDY_SCHEDULE(HL7Group):
    """HL7 v2 CSU_C09.STUDY_SCHEDULE group.

    Attributes:
        CSS (Optional[CSS]): Clinical Study Data Schedule Segment, optional
        STUDY_OBSERVATION (List[CSU_C09_STUDY_OBSERVATION]): required
        ORCRXARXR_SUPPGRP (List[CSU_C09_ORCRXARXR_SUPPGRP]): required
    """

    group_name = 'CSU_C09.STUDY_SCHEDULE'
    version = '2.5.1'
    declared_members = (
        Member('CSS', _CSS, 1, 0, 1, 'segment'),
        Member('STUDY_OBSERVATION', _CSU_C09_STUDY_OBSERVATION, 2, 1, None, 'group'),
        Member('ORCRXARXR_SUPPGRP', _CSU_C09_ORCRXARXR_SUPPGRP, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CSS', _CSS, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('STUDY_OBSERVATION', _CSU_C09_STUDY_OBSERVATION, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('ORCRXARXR_SUPPGRP', _CSU_C09_ORCRXARXR_SUPPGRP, 3, 1, None, 'group')),
        )),
    )

    CSS: Optional[_CSS] = Field(
        default=None,
        title="CSS",
        description="Clinical Study Data Schedule Segment",
    )

    STUDY_OBSERVATION: List[_CSU_C09_STUDY_OBSERVATION] = Field(
        min_length=1,
        title="STUDY_OBSERVATION",
    )

    ORCRXARXR_SUPPGRP: List[_CSU_C09_ORCRXARXR_SUPPGRP] = Field(
        min_length=1,
        title="ORCRXARXR_SUPPGRP",
    )

    model_config = ConfigDict(populate_by_name=True)
