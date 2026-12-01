"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORL_O40.SPECIMEN_IN_PACKAGE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM

from .ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE import ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE

_ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE = ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE
_SPM = SPM


class ORL_O40_SPECIMEN_IN_PACKAGE(HL7Group):
    """HL7 v2 ORL_O40.SPECIMEN_IN_PACKAGE group.

    Attributes:
        SPM (SPM): Specimen, required
        SPECIMEN_CONTAINER_IN_PACKAGE (Optional[List[ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE]]): optional
    """

    group_name = 'ORL_O40.SPECIMEN_IN_PACKAGE'
    version = '2.8.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SPECIMEN_CONTAINER_IN_PACKAGE', _ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_CONTAINER_IN_PACKAGE', _ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE, 2, 0, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SPECIMEN_CONTAINER_IN_PACKAGE: Optional[List[_ORL_O40_SPECIMEN_CONTAINER_IN_PACKAGE]] = Field(
        default=None,
        title="SPECIMEN_CONTAINER_IN_PACKAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
