from pydantic import BaseModel

# Input model
class BeamInput(BaseModel):
    span_m: float
    udl_kNm: float

# Output model
class BeamOutput(BaseModel):
    max_bending_moment_kNm: float
    max_shear_force_kN: float
