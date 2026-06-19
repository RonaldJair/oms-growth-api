from pydantic import BaseModel, Field, field_validator

class GrowthRequest(BaseModel):

    sex: str
    age_months: float = Field(gt=0)
    weight_kg: float = Field(gt=0)
    height_cm: float = Field(gt=0)

    @field_validator("sex")
    @classmethod
    def validate_sex(cls, value):

        value = value.upper()

        if value not in ["M", "F"]:
            raise ValueError("sex debe ser M o F")

        return value

    @field_validator("age_months")
    @classmethod
    def validate_age(cls, value):

        if value > 60:
            raise ValueError("age_months debe estar entre 0 y 60")

        return value