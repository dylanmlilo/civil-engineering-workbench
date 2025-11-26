from fastapi import APIRouter
from ..models.beam_models import BeamInput, BeamOutput
from engine.beam import design_simply_supported_beam

beam_router = APIRouter(prefix="/api/beam-design", tags=["Beam Design"])


@beam_router.post("/", response_model=BeamOutput)
def beam_design(data: BeamInput):
    result = design_simply_supported_beam(
        span_m=data.span_m,
        udl_kNm=data.udl_kNm
    )
    return result
