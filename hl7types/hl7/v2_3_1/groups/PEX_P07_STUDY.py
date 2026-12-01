"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PEX_P07.STUDY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CSP import CSP
from ..segments.CSR import CSR

_CSP = CSP
_CSR = CSR


class PEX_P07_STUDY(HL7Group):
    """HL7 v2 PEX_P07.STUDY group.

    Attributes:
        CSR (CSR): CSR - clinical study registration segment, required
        CSP (Optional[List[CSP]]): CSP - clinical study phase segment, optional
    """

    group_name = 'PEX_P07.STUDY'
    version = '2.3.1'
    declared_members = (
        Member('CSR', _CSR, 1, 1, 1, 'segment'),
        Member('CSP', _CSP, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CSR', _CSR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CSP', _CSP, 2, 0, None, 'segment')),
        )),
    )

    CSR: _CSR = Field(
        title="CSR",
        description="CSR - clinical study registration segment",
    )

    CSP: Optional[List[_CSP]] = Field(
        default=None,
        title="CSP",
        description="CSP - clinical study phase segment",
    )

    model_config = ConfigDict(populate_by_name=True)
