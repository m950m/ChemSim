class QuantumCalculator:
    def calculate_energy(self, mol, method="HF"):
        base = {"H": -0.5, "C": -5, "O": -8, "N": -7}
        E = sum(base.get(a, -1) for a in mol.atoms)
        return {"energy": E, "method": method, "unit":"Hartree"}
