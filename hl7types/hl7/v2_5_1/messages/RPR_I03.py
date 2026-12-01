"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RPR_I03
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.PID import PID
from ..segments.SFT import SFT

from ..groups.RPR_I03_PROVIDER import RPR_I03_PROVIDER

_MSA = MSA
_MSH = MSH
_NTE = NTE
_PID = PID
_RPR_I03_PROVIDER = RPR_I03_PROVIDER
_SFT = SFT


class RPR_I03(HL7Message):
    """RQI/RPR - Request/receipt of patient selection list (S11.3.3).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        MSA (MSA): Message Acknowledgment, required
        PROVIDER (List[RPR_I03_PROVIDER]): required
        PID (Optional[List[PID]]): Patient Identification, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    structure_id = 'RPR_I03'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('MSA', _MSA, 3, 1, 1, 'segment'),
        Member('PROVIDER', _RPR_I03_PROVIDER, 4, 1, None, 'group'),
        Member('PID', _PID, 5, 0, None, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MSA', _MSA, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('PROVIDER', _RPR_I03_PROVIDER, 4, 1, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PID', _PID, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    PROVIDER: List[_RPR_I03_PROVIDER] = Field(
        min_length=1,
        title="PROVIDER",
    )

    PID: Optional[List[_PID]] = Field(
        default=None,
        title="PID",
        description="Patient Identification",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
