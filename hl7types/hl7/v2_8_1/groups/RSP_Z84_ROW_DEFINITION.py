"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_Z84.ROW_DEFINITION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RDF import RDF
from ..segments.RDT import RDT

_RDF = RDF
_RDT = RDT


class RSP_Z84_ROW_DEFINITION(HL7Group):
    """HL7 v2 RSP_Z84.ROW_DEFINITION group.

    Attributes:
        RDF (RDF): Table Row Definition, required
        RDT (Optional[List[RDT]]): Table Row Data, optional
    """

    group_name = 'RSP_Z84.ROW_DEFINITION'
    version = '2.8.1'
    declared_members = (
        Member('RDF', _RDF, 1, 1, 1, 'segment'),
        Member('RDT', _RDT, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RDF', _RDF, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RDT', _RDT, 2, 0, None, 'segment')),
        )),
    )

    RDF: _RDF = Field(
        title="RDF",
        description="Table Row Definition",
    )

    RDT: Optional[List[_RDT]] = Field(
        default=None,
        title="RDT",
        description="Table Row Data",
    )

    model_config = ConfigDict(populate_by_name=True)
