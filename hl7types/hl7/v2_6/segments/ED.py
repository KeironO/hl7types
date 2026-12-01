"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ED
Type: Segment
"""
from __future__ import annotations

from pydantic import ConfigDict
from hl7types.hl7 import HL7Segment


class ED(HL7Segment):
    """Encapsulated Data (wrong segment) (S7.11.2)."""

    segment_id = 'ED'
    version = '2.6'

    pass

    model_config = ConfigDict(populate_by_name=True)
