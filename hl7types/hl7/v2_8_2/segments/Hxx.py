"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: Hxx
Type: Segment
"""
from __future__ import annotations

from pydantic import ConfigDict
from hl7types.hl7 import HL7Segment


class Hxx(HL7Segment):
    """any HL7 segment."""

    segment_id = 'Hxx'
    version = '2.8.2'

    pass

    model_config = ConfigDict(populate_by_name=True)
