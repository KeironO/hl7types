"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_E03.INVOICE_PROCESSING_RESULTS_INFO
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IPR import IPR

_IPR = IPR


class RSP_E03_INVOICE_PROCESSING_RESULTS_INFO(HL7Group):
    """HL7 v2 RSP_E03.INVOICE_PROCESSING_RESULTS_INFO group.

    Attributes:
        IPR (IPR): Invoice Processing Results, required
    """

    group_name = 'RSP_E03.INVOICE_PROCESSING_RESULTS_INFO'
    version = '2.7.1'
    declared_members = (
        Member('IPR', _IPR, 1, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IPR', _IPR, 1, 1, 1, 'segment')),
        )),
    )

    IPR: _IPR = Field(
        title="IPR",
        description="Invoice Processing Results",
    )

    model_config = ConfigDict(populate_by_name=True)
