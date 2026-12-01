"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MFN_M09.MF_TEST_CATEGORICAL
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE

from .MFN_M09_MF_TEST_CAT_DETAIL import MFN_M09_MF_TEST_CAT_DETAIL

_MFE = MFE
_MFN_M09_MF_TEST_CAT_DETAIL = MFN_M09_MF_TEST_CAT_DETAIL


class MFN_M09_MF_TEST_CATEGORICAL(HL7Group):
    """HL7 v2 MFN_M09.MF_TEST_CATEGORICAL group.

    Attributes:
        MFE (MFE): Master file entry segment, required
        MF_TEST_CAT_DETAIL (Optional[MFN_M09_MF_TEST_CAT_DETAIL]): optional
    """

    group_name = 'MFN_M09.MF_TEST_CATEGORICAL'
    version = '2.3'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('MF_TEST_CAT_DETAIL', _MFN_M09_MF_TEST_CAT_DETAIL, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('MF_TEST_CAT_DETAIL', _MFN_M09_MF_TEST_CAT_DETAIL, 2, 0, 1, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master file entry segment",
    )

    MF_TEST_CAT_DETAIL: Optional[_MFN_M09_MF_TEST_CAT_DETAIL] = Field(
        default=None,
        title="MF_TEST_CAT_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
