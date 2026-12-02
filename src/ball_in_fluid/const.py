from math import pi

def coefDrag(re: float) -> float:
    if re <= 0:
        return 0
    elif re <= 1:
        return 24/re
    elif re <= 10**3:
        return 18.5 / (re**0.6)
    else:
        return 0.5

constants = {
    "x0": 0,
    "v0": 0,
    "g": 9.81,
    "pi": pi
}

cases = {
    "conditionA": {
        "fluidDensity": 1.225,
        "fluidViscosity": 1.802e-5,
        "ballDiameter": 0.07366,
        "ballDensity": 692.9,
    },
    "conditionB": {
        "fluidDensity": 998.5,
        "fluidViscosity": 1.052e-3,
        "ballDiameter": 0.24257,
        "ballDensity": 80.3,
    },
}