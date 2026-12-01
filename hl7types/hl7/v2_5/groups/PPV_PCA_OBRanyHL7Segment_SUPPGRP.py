"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5
Class: PPV_PCA.OBRanyHL7Segment_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional, Any
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR

_OBR = OBR


class PPV_PCA_OBRanyHL7Segment_SUPPGRP(HL7Group):
    """HL7 v2 PPV_PCA.OBRanyHL7Segment_SUPPGRP group.

    Attributes:
        OBR (Optional[OBR]): Observation Request, optional
        anyhl7segment (Optional[Any]): optional
    """

    group_name = 'PPV_PCA.OBRanyHL7Segment_SUPPGRP'
    version = '2.5'
    declared_members = (
        Member('OBR', _OBR, 1, 0, 1, 'segment'),
        Member('anyhl7segment', None, 2, 0, 1, 'wildcard'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('anyhl7segment', None, 2, 1, 1, 'wildcard')),
        )),
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="Observation Request",
    )

    anyhl7segment: Optional[Any] = None

    model_config = ConfigDict(populate_by_name=True)
