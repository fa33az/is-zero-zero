import math
from is_zero_zero.provers.base import BaseProver, ProofResult


class ThermodynamicsProver(BaseProver):
    @property
    def name(self) -> str:
        return "Third Law of Thermodynamics Absolute Zero Entropy Prover"

    @property
    def paradigm(self) -> str:
        return "Thermodynamics"

    def execute_proof(self) -> ProofResult:
        # The Third Law of Thermodynamics states: As temperature T approaches absolute zero (0 Kelvin), 
        # the entropy S of a pure crystalline substance approaches a constant, which is defined as exactly 0.
        # S_0 = k_B * ln(Omega)
        # For a perfect crystal in ground state, multiplicity Omega = 1, so S_0 = k_B * ln(1) = 0.
        kB = 1.380649e-23  # Boltzmann constant
        omega = 1  # Multiplicity
        
        entropy_absolute_zero = kB * math.log(omega)
        
        success = bool(entropy_absolute_zero == 0.0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=entropy_absolute_zero,
            proof_value_right=0.0,
            execution_time_ns=0,
            details=(
                "Models the Third Law of Thermodynamics. For a perfect crystalline structure "
                "in its ground state, multiplicity Omega is 1. The residual entropy S_0 = kB * ln(1) "
                f"evaluates to exactly {entropy_absolute_zero} J/K at T = 0 K."
            )
        )


class SpecialRelativityProver(BaseProver):
    @property
    def name(self) -> str:
        return "Special Relativity Lorentz Time Dilation Prover"

    @property
    def paradigm(self) -> str:
        return "Special Relativity"

    def execute_proof(self) -> ProofResult:
        # Lorentz Factor gamma = 1 / sqrt(1 - v^2 / c^2)
        # Time Dilation: dt' = gamma * dt
        # When velocity v = 0 (rest frame), gamma = 1.0.
        # The time dilation difference (dt' - dt) = (gamma - 1) * dt = 0.
        c = 299792458.0  # Speed of light in m/s
        v = 0.0  # Stationary observer velocity
        dt = 100.0  # Proper time interval
        
        gamma = 1.0 / math.sqrt(1.0 - (v ** 2) / (c ** 2))
        dt_dilated = gamma * dt
        time_difference = dt_dilated - dt
        
        success = bool(time_difference == 0.0 and gamma == 1.0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=time_difference,
            proof_value_right=0.0,
            execution_time_ns=0,
            details=(
                "Computes the time dilation difference between proper time and dilated time under "
                f"Special Relativity Lorentz equations at velocity v = {v} m/s (stationary). "
                f"Lorentz factor gamma: {gamma}, proper time: {dt}s, dilated time: {dt_dilated}s, "
                f"time difference: {time_difference}s."
            )
        )
