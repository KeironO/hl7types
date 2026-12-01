"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M12.MF_OBS_ATTRIBUTES
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.OM1 import OM1
from ..segments.PRT import PRT

from .MFN_M12_MF_OBS_OTHER_ATTRIBUTES import MFN_M12_MF_OBS_OTHER_ATTRIBUTES

_MFE = MFE
_MFN_M12_MF_OBS_OTHER_ATTRIBUTES = MFN_M12_MF_OBS_OTHER_ATTRIBUTES
_OM1 = OM1
_PRT = PRT


class MFN_M12_MF_OBS_ATTRIBUTES(HL7Group):
    """HL7 v2 MFN_M12.MF_OBS_ATTRIBUTES group.

    Attributes:
        MFE (MFE): Master File Entry, required
        OM1 (OM1): General Segment, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        MF_OBS_OTHER_ATTRIBUTES (Optional[MFN_M12_MF_OBS_OTHER_ATTRIBUTES]): optional
    """

    group_name = 'MFN_M12.MF_OBS_ATTRIBUTES'
    version = '2.8.2'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('OM1', _OM1, 2, 1, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('MF_OBS_OTHER_ATTRIBUTES', _MFN_M12_MF_OBS_OTHER_ATTRIBUTES, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OM1', _OM1, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('MF_OBS_OTHER_ATTRIBUTES', _MFN_M12_MF_OBS_OTHER_ATTRIBUTES, 4, 0, 1, 'group')),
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

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    MF_OBS_OTHER_ATTRIBUTES: Optional[_MFN_M12_MF_OBS_OTHER_ATTRIBUTES] = Field(
        default=None,
        title="MF_OBS_OTHER_ATTRIBUTES",
    )

    model_config = ConfigDict(populate_by_name=True)
