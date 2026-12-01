"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: SIU_S12
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.SCH import SCH
from ..segments.TQ1 import TQ1

from ..groups.SIU_S12_PATIENT import SIU_S12_PATIENT
from ..groups.SIU_S12_RESOURCES import SIU_S12_RESOURCES

_MSH = MSH
_NTE = NTE
_SCH = SCH
_SIU_S12_PATIENT = SIU_S12_PATIENT
_SIU_S12_RESOURCES = SIU_S12_RESOURCES
_TQ1 = TQ1


class SIU_S12(HL7Message):
    """SIU/ACK - Notification of new appointment booking (S10.4).

    Attributes:
        MSH (MSH): Message Header, required
        SCH (SCH): Scheduling Activity Information, required
        TQ1 (Optional[List[TQ1]]): Timing/Quantity, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PATIENT (Optional[List[SIU_S12_PATIENT]]): optional
        RESOURCES (List[SIU_S12_RESOURCES]): required
    """

    structure_id = 'SIU_S12'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SCH', _SCH, 2, 1, 1, 'segment'),
        Member('TQ1', _TQ1, 3, 0, None, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('PATIENT', _SIU_S12_PATIENT, 5, 0, None, 'group'),
        Member('RESOURCES', _SIU_S12_RESOURCES, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('SCH', _SCH, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TQ1', _TQ1, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('PATIENT', _SIU_S12_PATIENT, 5, 0, None, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('RESOURCES', _SIU_S12_RESOURCES, 6, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SCH: _SCH = Field(
        title="SCH",
        description="Scheduling Activity Information",
    )

    TQ1: Optional[List[_TQ1]] = Field(
        default=None,
        title="TQ1",
        description="Timing/Quantity",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PATIENT: Optional[List[_SIU_S12_PATIENT]] = Field(
        default=None,
        title="PATIENT",
    )

    RESOURCES: List[_SIU_S12_RESOURCES] = Field(
        min_length=1,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
