import sympy
import numpy as np
from is_zero_zero.provers.base import BaseProver, ProofResult


class SubtractionProver(BaseProver):
    @property
    def name(self) -> str:
        return "Additive Inverse Subtraction Prover"

    @property
    def paradigm(self) -> str:
        return "Arithmetic"

    def execute_proof(self) -> ProofResult:
        left = 0
        right = 0
        val = left - right
        success = (val == 0)
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=left,
            proof_value_right=right,
            execution_time_ns=0,
            details=(
                "Asserts the additive identity property under subtraction. "
                "For any element x in a field, x - x = 0. Here, 0 - 0 evaluates to 0."
            )
        )


class SymbolicLimitProver(BaseProver):
    @property
    def name(self) -> str:
        return "Symbolic Limit Continuity Prover"

    @property
    def paradigm(self) -> str:
        return "Mathematical Analysis"

    def execute_proof(self) -> ProofResult:
        x = sympy.Symbol('x')
        # Compute limit of x as x approaches 0
        expr = x
        limit_val = sympy.limit(expr, x, 0)
        
        # Also compute limit of -x as x approaches 0
        limit_val_neg = sympy.limit(-expr, x, 0)
        
        success = (limit_val == 0 and limit_val_neg == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=int(limit_val),
            proof_value_right=int(limit_val_neg),
            execution_time_ns=0,
            details=(
                f"Evaluates the symbolic limit of identity function f(x) = x and f(x) = -x as x -> 0. "
                f"Left limit: {limit_val}, Right limit: {limit_val_neg}. Proves continuity at zero."
            )
        )


class MatrixDeterminantProver(BaseProver):
    @property
    def name(self) -> str:
        return "Trivial Matrix Determinant Prover"

    @property
    def paradigm(self) -> str:
        return "Linear Algebra"

    def execute_proof(self) -> ProofResult:
        # Define 2x2 zero matrix
        matrix = np.zeros((2, 2), dtype=int)
        det = int(np.linalg.det(matrix))
        
        # Analytical determinant calculation: ad - bc
        # [[a, b], [c, d]] where all are 0
        a = b = c = d = 0
        analytical_det = (a * d) - (b * c)
        
        success = (det == 0 and analytical_det == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=det,
            proof_value_right=analytical_det,
            execution_time_ns=0,
            details=(
                "Proves that the determinant of a 2x2 matrix of zeroes is zero. "
                f"Numerical determinant: {det}, Analytical determinant (ad - bc): {analytical_det}."
            )
        )


class PeanoInductionProver(BaseProver):
    @property
    def name(self) -> str:
        return "Peano Axiomatic Reflexivity Prover"

    @property
    def paradigm(self) -> str:
        return "Axiomatic Set Theory"

    def execute_proof(self) -> ProofResult:
        # In Peano arithmetic, zero (0) is a base element.
        # Axiom 1: 0 is a natural number.
        # Reflexivity of equality: x = x for all x. Thus, 0 = 0.
        # Let's model a Peano Number representation.
        class PeanoNat:
            def __init__(self, successor=None):
                self.successor = successor
            
            def is_zero(self) -> bool:
                return self.successor is None
            
            def __eq__(self, other) -> bool:
                if not isinstance(other, PeanoNat):
                    return False
                if self.is_zero() and other.is_zero():
                    return True
                if self.is_zero() or other.is_zero():
                    return False
                return self.successor == other.successor

        peano_zero_left = PeanoNat()
        peano_zero_right = PeanoNat()
        
        success = (peano_zero_left == peano_zero_right)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left="PeanoZero",
            proof_value_right="PeanoZero",
            execution_time_ns=0,
            details=(
                "Models natural numbers using Peano Axioms where 0 is represented as the initial element (no successor). "
                "Verifies reflexivity of the initial element instance under structural equality."
            )
        )
