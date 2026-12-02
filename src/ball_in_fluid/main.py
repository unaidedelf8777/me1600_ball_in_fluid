
from math import pi
import numpy as np
from typing import Callable, Tuple
import const

f = lambda t,s: s

def eulersMethod(
    f: Callable[float, float],
    h: float,
    s0: float
    ) -> Tuple[np.array[float], np.array[float]]:
    
    t = np.arange(0, 1+h, h)
    s = np.zeros(len(t))
    s[0] = s0
    
    for i in range(0, len(t) - 1):
        s[i+1] = s[i] + h*f(t[i],s[i])
    
    return (t, s)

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


def main():
    return

if __name__ == "__main__":
    main()