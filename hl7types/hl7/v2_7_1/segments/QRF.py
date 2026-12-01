"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: QRF
Type: Segment
"""
from __future__ import annotations

from pydantic import ConfigDict
from hl7types.hl7 import HL7Segment


class QRF(HL7Segment):
    """deleted."""

    segment_id = 'QRF'
    version = '2.7.1'

    pass

    model_config = ConfigDict(populate_by_name=True)
