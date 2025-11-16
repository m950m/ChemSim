import numpy as np
from core.molecule import Molecule

def water():
    atoms = ["O","H","H"]
    coords = [
        [0.0,     0.0,     0.0],
        [0.757,   0.586,   0.0],
        [-0.757,  0.586,   0.0]
    ]
    return Molecule(atoms, coords)

def methane():
    atoms = ["C","H","H","H","H"]
    coords = [
        [0,0,0],
        [0.63, 0.63, 0.63],
        [-0.63,-0.63, 0.63],
        [-0.63, 0.63,-0.63],
        [0.63,-0.63,-0.63]
    ]
    return Molecule(atoms, coords)

def ammonia():
    atoms = ["N","H","H","H"]
    coords = [
        [0.0, 0.0, 0.1],
        [0.94, 0.0, -0.3],
        [-0.47, 0.81, -0.3],
        [-0.47,-0.81, -0.3]
    ]
    return Molecule(atoms, coords)
