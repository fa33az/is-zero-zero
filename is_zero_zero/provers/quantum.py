import numpy as np
from is_zero_zero.provers.base import BaseProver, ProofResult


class QuantumZeroStateProver(BaseProver):
    @property
    def name(self) -> str:
        return "Quantum Qubit State Measurement Prover"

    @property
    def paradigm(self) -> str:
        return "Quantum Mechanics & Quantum Computing"

    def execute_proof(self) -> ProofResult:
        # A qubit in the |0> state is represented by the vector [1, 0]^T
        # State vector: psi = alpha*|0> + beta*|1>
        # For state |0>: alpha = 1, beta = 0
        state_0 = np.array([1.0, 0.0], dtype=complex)
        
        # Quantum Measurement Postulate: Probability of measuring outcome '0' is:
        # P(0) = |<0|psi>|^2
        # Projector for state |0>: |0><0| = [[1, 0], [0, 0]]
        projector_0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)
        
        # Calculate expected value of projector_0: <psi| projector_0 |psi>
        conj_state = np.conj(state_0)
        expected_value = np.dot(conj_state, np.dot(projector_0, state_0))
        
        # Probability of state |1>: P(1) = |<1|psi>|^2 = <psi| projector_1 |psi>
        projector_1 = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex)
        expected_value_1 = np.dot(conj_state, np.dot(projector_1, state_0))
        
        success = bool(np.isclose(expected_value, 1.0) and np.isclose(expected_value_1, 0.0))
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=int(np.real(expected_value_1)), # P(1) = 0
            proof_value_right=0,
            execution_time_ns=0,
            details=(
                "Models a single qubit state vector initialized in ground state |0>. "
                "Calculates measurement probabilities using Dirac bra-ket formalism. "
                f"Ground state probability P(0) = {expected_value.real:.4f}. "
                f"Excited state probability P(1) = {expected_value_1.real:.4f}. "
                "The system collapsed state collapses with 100% certainty to 0."
            )
        )
