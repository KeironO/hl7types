"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5
Class: PPV_PCA.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PPV_PCA_OBRanyHL7Segment_SUPPGRP import PPV_PCA_OBRanyHL7Segment_SUPPGRP
from .PPV_PCA_ORDER_OBSERVATION import PPV_PCA_ORDER_OBSERVATION

_NTE = NTE
_PPV_PCA_OBRanyHL7Segment_SUPPGRP = PPV_PCA_OBRanyHL7Segment_SUPPGRP
_PPV_PCA_ORDER_OBSERVATION = PPV_PCA_ORDER_OBSERVATION
_VAR = VAR


class PPV_PCA_ORDER_DETAIL(HL7Group):
    """HL7 v2 PPV_PCA.ORDER_DETAIL group.

    Attributes:
        OBRanyHL7Segment_SUPPGRP (PPV_PCA_OBRanyHL7Segment_SUPPGRP): required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        VAR (Optional[List[VAR]]): Variance, optional
        ORDER_OBSERVATION (Optional[List[PPV_PCA_ORDER_OBSERVATION]]): optional
    """

    group_name = 'PPV_PCA.ORDER_DETAIL'
    version = '2.5'
    declared_members = (
        Member('OBRanyHL7Segment_SUPPGRP', _PPV_PCA_OBRanyHL7Segment_SUPPGRP, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('ORDER_OBSERVATION', _PPV_PCA_ORDER_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBRanyHL7Segment_SUPPGRP', _PPV_PCA_OBRanyHL7Segment_SUPPGRP, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ORDER_OBSERVATION', _PPV_PCA_ORDER_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    OBRanyHL7Segment_SUPPGRP: _PPV_PCA_OBRanyHL7Segment_SUPPGRP = Field(
        title="OBRanyHL7Segment_SUPPGRP",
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

    ORDER_OBSERVATION: Optional[List[_PPV_PCA_ORDER_OBSERVATION]] = Field(
        default=None,
        title="ORDER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
