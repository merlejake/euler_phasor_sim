import math
import sys
def euler_phasor(theta:float ,r:float = 1.0):
    cos_theta = r * math.cos(theta)
    sin_theta = r * math.sin(theta)

    return math.complex(cos_theta,sin_theta)

def rotate_vector_2d(x: float,y: float, theta: float):
    real_float = (math.sqrt(x) * math.cos(theta)) + ((math.sqrt(y)*-1) * math.sin(theta))
    imagin_float = (x*y*math.cos(theta))+((x*y*math.sin(theta)))
    return tuple(real_float,imagin_float)

def phasor_superposition(amplitudes: list[float],phases: list[float]):
    components = []
    zr_total = 0
    zi_total = 0


    if len(phases) == 0 or len(amplitudes) == 0:
        raise ValueError(f"one or more lists found empty")
    if len(amplitudes)!= len(phases):
        raise ValueError(f"lists are not equal lengths")

    for i in range(len(phases)):
        if amplitudes[i] <0:
            raise ValueError(f"for iteration {i} aplitude = {amplitudes[i]}")
        zr = amplitudes[i]*math.cos(phases[i])
        zi = amplitudes[i]*math.sin(phases[i])

        components.append(complex(zr,zi))
        zr_total +=zr
        zi_total +=zi

    z_total = complex(zr_total,zi_total)
    magnitude_ztotal = math.sqrt((zi_total**2) +(zr_total**2))
    intensity_ztotal = (magnitude_ztotal)**2
    phase_radians = math.atan2(zi_total,zr_total)


    return {"components": components , "z_total": z_total, "magnitude": magnitude_ztotal, "intensity":intensity_ztotal, "phase_rad": phase_radians}

def two_wave_interference(a1:float|int,a2:float|int,delta_phi:float|int):
    if a1 < 0 or a2 < 0:
        raise ValueError(f"input value is negative")
    
    return math.sqrt(max(0.0,(a1**2)+(a2**2)+(2*a1*a2)*math.cos(delta_phi)))

    
if __name__ == "__main__":




    print(root_of_unity_sum(-1.0, 4.5, 1.23))
