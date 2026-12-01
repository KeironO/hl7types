"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OUL_R24.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC

from .OUL_R24_OBXTCDSIDNTE_SUPPGRP import OUL_R24_OBXTCDSIDNTE_SUPPGRP
from .OUL_R24_SPMOBXSACINV_SUPPGRP import OUL_R24_SPMOBXSACINV_SUPPGRP
from .OUL_R24_TQ1TQ2_SUPPGRP import OUL_R24_TQ1TQ2_SUPPGRP

_CTI = CTI
_NTE = NTE
_OBR = OBR
_ORC = ORC
_OUL_R24_OBXTCDSIDNTE_SUPPGRP = OUL_R24_OBXTCDSIDNTE_SUPPGRP
_OUL_R24_SPMOBXSACINV_SUPPGRP = OUL_R24_SPMOBXSACINV_SUPPGRP
_OUL_R24_TQ1TQ2_SUPPGRP = OUL_R24_TQ1TQ2_SUPPGRP


class OUL_R24_ORDER(HL7Group):
    """HL7 v2 OUL_R24.ORDER group.

    Attributes:
        OBR (OBR): Observation Request, required
        ORC (Optional[ORC]): Common Order, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TQ1TQ2_SUPPGRP (Optional[List[OUL_R24_TQ1TQ2_SUPPGRP]]): optional
        SPMOBXSACINV_SUPPGRP (Optional[List[OUL_R24_SPMOBXSACINV_SUPPGRP]]): optional
        OBXTCDSIDNTE_SUPPGRP (Optional[List[OUL_R24_OBXTCDSIDNTE_SUPPGRP]]): optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'OUL_R24.ORDER'
    version = '2.5.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('ORC', _ORC, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('TQ1TQ2_SUPPGRP', _OUL_R24_TQ1TQ2_SUPPGRP, 4, 0, None, 'group'),
        Member('SPMOBXSACINV_SUPPGRP', _OUL_R24_SPMOBXSACINV_SUPPGRP, 5, 0, None, 'group'),
        Member('OBXTCDSIDNTE_SUPPGRP', _OUL_R24_OBXTCDSIDNTE_SUPPGRP, 6, 0, None, 'group'),
        Member('CTI', _CTI, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORC', _ORC, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('TQ1TQ2_SUPPGRP', _OUL_R24_TQ1TQ2_SUPPGRP, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('SPMOBXSACINV_SUPPGRP', _OUL_R24_SPMOBXSACINV_SUPPGRP, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('OBXTCDSIDNTE_SUPPGRP', _OUL_R24_OBXTCDSIDNTE_SUPPGRP, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('CTI', _CTI, 7, 0, None, 'segment')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="Common Order",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TQ1TQ2_SUPPGRP: Optional[List[_OUL_R24_TQ1TQ2_SUPPGRP]] = Field(
        default=None,
        title="TQ1TQ2_SUPPGRP",
    )

    SPMOBXSACINV_SUPPGRP: Optional[List[_OUL_R24_SPMOBXSACINV_SUPPGRP]] = Field(
        default=None,
        title="SPMOBXSACINV_SUPPGRP",
    )

    OBXTCDSIDNTE_SUPPGRP: Optional[List[_OUL_R24_OBXTCDSIDNTE_SUPPGRP]] = Field(
        default=None,
        title="OBXTCDSIDNTE_SUPPGRP",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
