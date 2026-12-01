"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: UB1
Type: Segment
"""
from __future__ import annotations

from pydantic import ConfigDict
from hl7types.hl7 import HL7Segment


class UB1(HL7Segment):
    """HL7 v2 UB1 segment."""

    segment_id = 'UB1'
    version = '2.8.1'

    pass

    model_config = ConfigDict(populate_by_name=True)
