"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: MFN_M12.MF_OBS_ATTRIBUTES
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.OM1 import OM1
from ..segments.OM7 import OM7

_MFE = MFE
_OM1 = OM1
_OM7 = OM7


class MFN_M12_MF_OBS_ATTRIBUTES(HL7Group):
    """HL7 v2 MFN_M12.MF_OBS_ATTRIBUTES group.

    Attributes:
        MFE (MFE): Master File Entry, required
        OM1 (OM1): General Segment, required
        OM7 (Optional[OM7]): Additional Basic Attributes, optional
    """

    group_name = 'MFN_M12.MF_OBS_ATTRIBUTES'
    version = '2.7.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('OM1', _OM1, 2, 1, 1, 'segment'),
        Member('OM7', _OM7, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OM1', _OM1, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('OM7', _OM7, 3, 0, 1, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    OM1: _OM1 = Field(
        title="OM1",
        description="General Segment",
    )

    OM7: Optional[_OM7] = Field(
        default=None,
        title="OM7",
        description="Additional Basic Attributes",
    )

    model_config = ConfigDict(populate_by_name=True)
