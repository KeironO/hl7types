"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ED
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .HD import HD


class ED(HL7Composite):
    """Encapsulated data (S2.A.1.24).

    Attributes
    ----------
    ed_1 : HD | None
        ED.1 (opt) - Source Application (HD)

    ed_2 : str | None
        ED.2 (opt) - Type of Data (ID)

    ed_3 : str | None
        ED.3 (opt) - Data Subtype (ID)

    ed_4 : str | None
        ED.4 (opt) - Encoding (ID)

    ed_5 : str | None
        ED.5 (opt) - Data (TX)
    """

    datatype_id = 'ED'
    version = '2.5.1'

    ed_1: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ed_1",
            "source_application",
            "ED.1",
        ),
        serialization_alias="ED.1",
        title="Source Application",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ed_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ed_2",
            "type_of_data",
            "ED.2",
        ),
        serialization_alias="ED.2",
        title="Type of Data",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ed_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ed_3",
            "data_subtype",
            "ED.3",
        ),
        serialization_alias="ED.3",
        title="Data Subtype",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ed_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ed_4",
            "encoding",
            "ED.4",
        ),
        serialization_alias="ED.4",
        title="Encoding",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ed_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ed_5",
            "data",
            "ED.5",
        ),
        serialization_alias="ED.5",
        title="Data",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
