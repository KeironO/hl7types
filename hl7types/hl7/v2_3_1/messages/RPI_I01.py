"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RPI_I01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.NTE import NTE
from ..segments.PID import PID

from ..groups.RPI_I01_GUARANTOR_INSURANCE import RPI_I01_GUARANTOR_INSURANCE
from ..groups.RPI_I01_PROVIDER import RPI_I01_PROVIDER

_MSA = MSA
_MSH = MSH
_NK1 = NK1
_NTE = NTE
_PID = PID
_RPI_I01_GUARANTOR_INSURANCE = RPI_I01_GUARANTOR_INSURANCE
_RPI_I01_PROVIDER = RPI_I01_PROVIDER


class RPI_I01(HL7Message):
    """RQI/RPI - Request for insurance information.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        MSA (MSA): MSA - message acknowledgment segment, required
        PROVIDER (List[RPI_I01_PROVIDER]): required
        PID (PID): PID - patient identification segment, required
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
        GUARANTOR_INSURANCE (Optional[RPI_I01_GUARANTOR_INSURANCE]): optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    structure_id = 'RPI_I01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('PROVIDER', _RPI_I01_PROVIDER, 3, 1, None, 'group'),
        Member('PID', _PID, 4, 1, 1, 'segment'),
        Member('NK1', _NK1, 5, 0, None, 'segment'),
        Member('GUARANTOR_INSURANCE', _RPI_I01_GUARANTOR_INSURANCE, 6, 0, 1, 'group'),
        Member('NTE', _NTE, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('PROVIDER', _RPI_I01_PROVIDER, 3, 1, None, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('PID', _PID, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NK1', _NK1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('GUARANTOR_INSURANCE', _RPI_I01_GUARANTOR_INSURANCE, 6, 0, 1, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('NTE', _NTE, 7, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MSA - message acknowledgment segment",
    )

    PROVIDER: List[_RPI_I01_PROVIDER] = Field(
        min_length=1,
        title="PROVIDER",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="NK1 - next of kin / associated parties segment-",
    )

    GUARANTOR_INSURANCE: Optional[_RPI_I01_GUARANTOR_INSURANCE] = Field(
        default=None,
        title="GUARANTOR_INSURANCE",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
