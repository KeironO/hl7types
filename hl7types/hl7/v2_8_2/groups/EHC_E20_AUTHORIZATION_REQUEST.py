"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E20.AUTHORIZATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.IVC import IVC
from ..segments.LOC import LOC
from ..segments.ROL import ROL

from .EHC_E20_PAT_INFO import EHC_E20_PAT_INFO
from .EHC_E20_PSL_ITEM_INFO import EHC_E20_PSL_ITEM_INFO

_CTD = CTD
_EHC_E20_PAT_INFO = EHC_E20_PAT_INFO
_EHC_E20_PSL_ITEM_INFO = EHC_E20_PSL_ITEM_INFO
_IVC = IVC
_LOC = LOC
_ROL = ROL


class EHC_E20_AUTHORIZATION_REQUEST(HL7Group):
    """HL7 v2 EHC_E20.AUTHORIZATION_REQUEST group.

    Attributes:
        IVC (Optional[IVC]): Invoice Segment, optional
        CTD (Optional[List[CTD]]): Contact Data, optional
        LOC (Optional[List[LOC]]): Location Identification, optional
        ROL (Optional[List[ROL]]): Role, optional
        PAT_INFO (Optional[List[EHC_E20_PAT_INFO]]): optional
        PSL_ITEM_INFO (Optional[List[EHC_E20_PSL_ITEM_INFO]]): optional
    """

    group_name = 'EHC_E20.AUTHORIZATION_REQUEST'
    version = '2.8.2'
    declared_members = (
        Member('IVC', _IVC, 1, 0, 1, 'segment'),
        Member('CTD', _CTD, 2, 0, None, 'segment'),
        Member('LOC', _LOC, 3, 0, None, 'segment'),
        Member('ROL', _ROL, 4, 0, None, 'segment'),
        Member('PAT_INFO', _EHC_E20_PAT_INFO, 5, 0, None, 'group'),
        Member('PSL_ITEM_INFO', _EHC_E20_PSL_ITEM_INFO, 6, 0, None, 'group'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IVC', _IVC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('CTD', _CTD, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('LOC', _LOC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ROL', _ROL, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('PAT_INFO', _EHC_E20_PAT_INFO, 5, 1, None, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('PSL_ITEM_INFO', _EHC_E20_PSL_ITEM_INFO, 6, 1, None, 'group')),
        )),
    )

    IVC: Optional[_IVC] = Field(
        default=None,
        title="IVC",
        description="Invoice Segment",
    )

    CTD: Optional[List[_CTD]] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    LOC: Optional[List[_LOC]] = Field(
        default=None,
        title="LOC",
        description="Location Identification",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    PAT_INFO: Optional[List[_EHC_E20_PAT_INFO]] = Field(
        default=None,
        title="PAT_INFO",
    )

    PSL_ITEM_INFO: Optional[List[_EHC_E20_PSL_ITEM_INFO]] = Field(
        default=None,
        title="PSL_ITEM_INFO",
    )

    model_config = ConfigDict(populate_by_name=True)
