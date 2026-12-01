"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPV_PCA.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID

from .PPV_PCA_GOAL import PPV_PCA_GOAL
from .PPV_PCA_PATIENT_VISIT import PPV_PCA_PATIENT_VISIT

_PID = PID
_PPV_PCA_GOAL = PPV_PCA_GOAL
_PPV_PCA_PATIENT_VISIT = PPV_PCA_PATIENT_VISIT


class PPV_PCA_PATIENT(HL7Group):
    """HL7 v2 PPV_PCA.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PATIENT_VISIT (Optional[PPV_PCA_PATIENT_VISIT]): optional
        GOAL (List[PPV_PCA_GOAL]): required
    """

    group_name = 'PPV_PCA.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PATIENT_VISIT', _PPV_PCA_PATIENT_VISIT, 2, 0, 1, 'group'),
        Member('GOAL', _PPV_PCA_GOAL, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT_VISIT', _PPV_PCA_PATIENT_VISIT, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('GOAL', _PPV_PCA_GOAL, 3, 1, None, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PATIENT_VISIT: Optional[_PPV_PCA_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    GOAL: List[_PPV_PCA_GOAL] = Field(
        min_length=1,
        title="GOAL",
    )

    model_config = ConfigDict(populate_by_name=True)
