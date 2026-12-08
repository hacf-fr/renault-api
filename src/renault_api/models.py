"""Models for Renault API."""

from dataclasses import dataclass
from typing import Any

import marshmallow


@dataclass
class BaseModel:
    """Base model for Gigya and Kamereon models to include raw_data."""

    raw_data: dict[str, Any]


class BaseSchema(marshmallow.Schema):
    """Base schema for Gigya and Kamereon models to exclude unknown fields."""

    class Meta:  # ty: ignore[incompatible-attribute-override]  # astral-sh/ty#4711
        """Force unknown fields to 'exclude'."""

        unknown = marshmallow.EXCLUDE

    @marshmallow.pre_load
    def get_raw_data(self, data, **kwargs):
        """Ensure raw_data is added to the data set."""
        return {"raw_data": data, **data}
