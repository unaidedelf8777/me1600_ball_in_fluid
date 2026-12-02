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
