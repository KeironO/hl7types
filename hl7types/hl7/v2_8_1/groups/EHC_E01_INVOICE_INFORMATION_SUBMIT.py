"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E01.INVOICE_INFORMATION_SUBMIT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AUT import AUT
from ..segments.CTD import CTD
from ..segments.IVC import IVC
from ..segments.LOC import LOC
from ..segments.PRT import PRT
from ..segments.PYE import PYE
from ..segments.ROL import ROL

from .EHC_E01_PRODUCT_SERVICE_SECTION import EHC_E01_PRODUCT_SERVICE_SECTION

_AUT = AUT
_CTD = CTD
_EHC_E01_PRODUCT_SERVICE_SECTION = EHC_E01_PRODUCT_SERVICE_SECTION
_IVC = IVC
_LOC = LOC
_PRT = PRT
_PYE = PYE
_ROL = ROL


class EHC_E01_INVOICE_INFORMATION_SUBMIT(HL7Group):
    """HL7 v2 EHC_E01.INVOICE_INFORMATION_SUBMIT group.

    Attributes:
        IVC (Optional[IVC]): Invoice Segment, optional
        PYE (Optional[PYE]): Payee Information, optional
        CTD (Optional[List[CTD]]): Contact Data, optional
        AUT (Optional[AUT]): Authorization Information, optional
        LOC (Optional[List[LOC]]): Location Identification, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
        PRODUCT_SERVICE_SECTION (Optional[List[EHC_E01_PRODUCT_SERVICE_SECTION]]): optional
    """

    group_name = 'EHC_E01.INVOICE_INFORMATION_SUBMIT'
    version = '2.8.1'
    declared_members = (
        Member('IVC', _IVC, 1, 0, 1, 'segment'),
        Member('PYE', _PYE, 2, 0, 1, 'segment'),
        Member('CTD', _CTD, 3, 0, None, 'segment'),
        Member('AUT', _AUT, 4, 0, 1, 'segment'),
        Member('LOC', _LOC, 5, 0, None, 'segment'),
        Member('PRT', _PRT, 6, 0, None, 'segment'),
        Member('ROL', _ROL, 7, 0, None, 'segment'),
        Member('PRODUCT_SERVICE_SECTION', _EHC_E01_PRODUCT_SERVICE_SECTION, 8, 0, None, 'group'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IVC', _IVC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PYE', _PYE, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('CTD', _CTD, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('AUT', _AUT, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('LOC', _LOC, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('ROL', _ROL, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 1, None, member=Member('PRODUCT_SERVICE_SECTION', _EHC_E01_PRODUCT_SERVICE_SECTION, 8, 1, None, 'group')),
        )),
    )

    IVC: Optional[_IVC] = Field(
        default=None,
        title="IVC",
        description="Invoice Segment",
    )

    PYE: Optional[_PYE] = Field(
        default=None,
        title="PYE",
        description="Payee Information",
    )

    CTD: Optional[List[_CTD]] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    AUT: Optional[_AUT] = Field(
        default=None,
        title="AUT",
        description="Authorization Information",
    )

    LOC: Optional[List[_LOC]] = Field(
        default=None,
        title="LOC",
        description="Location Identification",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    PRODUCT_SERVICE_SECTION: Optional[List[_EHC_E01_PRODUCT_SERVICE_SECTION]] = Field(
        default=None,
        title="PRODUCT_SERVICE_SECTION",
    )

    model_config = ConfigDict(populate_by_name=True)
