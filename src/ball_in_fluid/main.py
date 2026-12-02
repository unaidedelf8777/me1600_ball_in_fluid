
from math import pi
import numpy as np
from typing import Callable, Tuple
import matplotlib.pyplot as plt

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

# plt.figure(1)
# #plots the reynolds number and the drag coeeficients on the plot and sets their line tipe to lines between the values represented as dots​
# plt.plot(position, t, "--o", label = "Position)​
# plt.plot(velocity, t, "--o", label = "Velocity")
# #gives the figure a title​
# plt.title("Position and Velocity vs. Time")
# #makes the tick marks face inwards​
# plt.tick_params(axis="x", direction="in")
# plt.tick_params(axis="y", direction="in")
# #puts the scale of the pot as logarithmic​
# plt.xscale("log")
# plt.yscale("log")
# #labels the axises​
# plt.ylabel("Position (m), Velocity (m/s)")
# plt.xlabel("Time (s)")
# plt.legend()
# #turns of small tick marks in between the major tick marks​
# plt.minorticks_off()

def validateInput(inp: str, t: function) -> tuple[bool, str | any, str | None]:
    # standard try catch using `t` as a validator.
    # kind of like pydantic
    try:
        # try parsing it with the "parsing" / validation function
        temp = t(inp)
        # if it hasn't errored by here we can return the value.
        return (True, temp, None)
    except (ValueError, TypeError) as e:
        # Error, return the error string and the input since parsing failed.
        return (False, inp, str(e))

def collectInput(prompt: str, t: function) -> any:
    # input loop. loop until user gives a valid input
    # according to the rules set by the validator.
    while True:
        # get the users input
        inp = input(prompt)
        # match on validate input
        match validateInput(inp,t):
            # If true, return the value of out
            case (True, out, _):
                return out
            # if false loop back
            case (False, out, e):
                print(e)
                continue

#calculations
def reynolds_number(v: float, rho_liquid: float, diameter: float, viscosity: float) -> float:
    return rho_liquid * abs(v) * diameter / viscosity    #Reynold's Number Equation
    
def ball_mass(rhoBall: float, diameter: float) -> float:
    return rhoBall*1/6*pi*diameter**3                    # mass = density * sphere volume

def net_force(velocity: float, rhoLiquid: float, rhoBall: float, diameter: float, viscosity: float) -> float:
    # positive is up, same as the assignment
    cD = coefDrag(reynolds_number(velocity, rhoLiquid, diameter, viscosity))
    buoyancy = rhoLiquid*(1/6)*pi*diameter**3*9.81
    weight = ball_mass(rhoBall, diameter)*9.81
    # velocity*abs(velocity) keeps drag opposing motion whether the ball rises or sinks
    drag = pi/8*rhoLiquid*velocity*abs(velocity)*cD*diameter**2
    return buoyancy - drag - weight

def accel(velocity: float, rhoLiquid: float, rhoBall: float, diameter: float, viscosity: float) -> float:
    return net_force(velocity, rhoLiquid, rhoBall, diameter, viscosity)/ball_mass(rhoBall, diameter)


     
def main():
    inputs = {
        "rhoLiquid": collectInput("What is the fluid density? ", float),
        "viscosity": collectInput("What is the fluid viscosity? ", float),
        "diameter": collectInput("What is the ball diameter (m)? ", float),
        "rhoBall": collectInput("What is the ball density? ", float)
    }
    def f(t: float, s: np.ndarray) -> np.ndarray:
        return np.array([s[1], accel(s[1], **inputs)])
    # x0, v0
    s0 = np.array([0,0])
    
    t, s = eulersMethod(f, 0.001, s0)
    
    
    
    
    
    
    
    

if __name__ == "__main__":
    main()