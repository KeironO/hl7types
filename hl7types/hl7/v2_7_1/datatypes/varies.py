"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: varies
Type: Datatype
"""
from __future__ import annotations

from pydantic import ConfigDict
from hl7types.hl7 import HL7Composite


class varies(HL7Composite):
    """HL7 v2 varies data type."""

    datatype_id = 'varies'
    version = '2.7.1'

    pass

    model_config = ConfigDict(populate_by_name=True)
