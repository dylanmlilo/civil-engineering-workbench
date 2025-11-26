"""
Beam design calculations for civil engineering applications.
Includes reinforcement design, deflection calculations, and strength checks.
"""


def design_simply_supported_beam(span_m: float, udl_kNm: float):
    """
    Calculates maximum bending moment and shear force
    for a simply supported beam under UDL.
    
    Inputs:
    - span_m: Beam span in meters
    - udl_kNm: Uniformly distributed load in kN/m

    Returns:
    - dict containing Mmax and Vmax
    """

    # Bending moment formula: M = w * L^2 / 8
    moment = udl_kNm * (span_m ** 2) / 8

    # Shear force formula: V = w * L / 2
    shear = udl_kNm * span_m / 2

    return {
        "max_bending_moment_kNm": round(moment, 3),
        "max_shear_force_kN": round(shear, 3)
    }