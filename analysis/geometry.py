import numpy as np

class GeometryAnalyzer:
    def bonds(self, molecule):
        out = []
        for i in range(molecule.natoms):
            for j in range(i+1, molecule.natoms):
                d = molecule.bond_length(i, j)
                if d < 1.9:
                    out.append((i,j,d))
        return out
