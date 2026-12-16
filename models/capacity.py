"""Conditional energy and thermal accounting; SI units."""
import math
SOLAR_LUMINOSITY = 3.828e26
SIGMA = 5.670374419e-8

def capacity(luminosity, capture, efficiency, shares, watts):
    if not (0 <= capture <= 1 and 0 <= efficiency <= 1 and luminosity >= 0):
        raise ValueError('invalid energy parameters')
    if set(shares) != set(watts) or any(x < 0 for x in shares.values()) or sum(shares.values()) > 1 + 1e-12 or any(x <= 0 for x in watts.values()):
        raise ValueError('invalid allocation')
    power = luminosity * capture * efficiency
    return {k: power * shares[k] / watts[k] for k in shares}

def radiator_area(power, temperature, background=2.725, emissivity=1):
    if power < 0 or temperature <= background or not 0 < emissivity <= 1:
        raise ValueError('invalid radiator parameters')
    return power / (emissivity * SIGMA * (temperature**4-background**4))

if __name__ == '__main__':
    shares = dict(biological=.05, mechanical=.10, virtual=.35, ai=.30)
    watts = dict(biological=20000, mechanical=1000, virtual=100, ai=10)
    for k,v in capacity(SOLAR_LUMINOSITY, .01, .30, shares, watts).items():
        print(f'{k}: {v:.4e}')
    print('Ideal radiator area (m²):', radiator_area(SOLAR_LUMINOSITY*.01,300))
