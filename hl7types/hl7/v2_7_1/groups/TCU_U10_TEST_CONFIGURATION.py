"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: TCU_U10.TEST_CONFIGURATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM
from ..segments.TCC import TCC

_SPM = SPM
_TCC = TCC


class TCU_U10_TEST_CONFIGURATION(HL7Group):
    """HL7 v2 TCU_U10.TEST_CONFIGURATION group.

    Attributes:
        SPM (Optional[SPM]): Specimen, optional
        TCC (List[TCC]): Test Code Configuration, required
    """

    group_name = 'TCU_U10.TEST_CONFIGURATION'
    version = '2.7.1'
    declared_members = (
        Member('SPM', _SPM, 1, 0, 1, 'segment'),
        Member('TCC', _TCC, 2, 1, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('SPM', _SPM, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('TCC', _TCC, 2, 1, None, 'segment')),
        )),
    )

    SPM: Optional[_SPM] = Field(
        default=None,
        title="SPM",
        description="Specimen",
    )

    TCC: List[_TCC] = Field(
        min_length=1,
        title="TCC",
        description="Test Code Configuration",
    )

    model_config = ConfigDict(populate_by_name=True)
