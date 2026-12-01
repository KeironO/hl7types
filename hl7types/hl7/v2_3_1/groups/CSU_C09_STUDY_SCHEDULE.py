"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CSU_C09.STUDY_SCHEDULE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CSS import CSS

from .CSU_C09_STUDY_OBSERVATION import CSU_C09_STUDY_OBSERVATION
from .CSU_C09_STUDY_PHARM import CSU_C09_STUDY_PHARM

_CSS = CSS
_CSU_C09_STUDY_OBSERVATION = CSU_C09_STUDY_OBSERVATION
_CSU_C09_STUDY_PHARM = CSU_C09_STUDY_PHARM


class CSU_C09_STUDY_SCHEDULE(HL7Group):
    """HL7 v2 CSU_C09.STUDY_SCHEDULE group.

    Attributes:
        CSS (Optional[CSS]): CSS - clinical study data schedule segment, optional
        STUDY_OBSERVATION (List[CSU_C09_STUDY_OBSERVATION]): required
        STUDY_PHARM (List[CSU_C09_STUDY_PHARM]): required
    """

    group_name = 'CSU_C09.STUDY_SCHEDULE'
    version = '2.3.1'
    declared_members = (
        Member('CSS', _CSS, 1, 0, 1, 'segment'),
        Member('STUDY_OBSERVATION', _CSU_C09_STUDY_OBSERVATION, 2, 1, None, 'group'),
        Member('STUDY_PHARM', _CSU_C09_STUDY_PHARM, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CSS', _CSS, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('STUDY_OBSERVATION', _CSU_C09_STUDY_OBSERVATION, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('STUDY_PHARM', _CSU_C09_STUDY_PHARM, 3, 1, None, 'group')),
        )),
    )

    CSS: Optional[_CSS] = Field(
        default=None,
        title="CSS",
        description="CSS - clinical study data schedule segment",
    )

    STUDY_OBSERVATION: List[_CSU_C09_STUDY_OBSERVATION] = Field(
        min_length=1,
        title="STUDY_OBSERVATION",
    )

    STUDY_PHARM: List[_CSU_C09_STUDY_PHARM] = Field(
        min_length=1,
        title="STUDY_PHARM",
    )

    model_config = ConfigDict(populate_by_name=True)
