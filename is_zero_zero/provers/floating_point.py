import sys
from is_zero_zero.provers.base import BaseProver, ProofResult


class NegativeZeroProver(BaseProver):
    @property
    def name(self) -> str:
        return "IEEE-754 Negative Zero Equivalence Prover"

    @property
    def paradigm(self) -> str:
        return "IEEE-754 Floating-Point Arithmetic"

    def execute_proof(self) -> ProofResult:
        pos_zero = 0.0
        neg_zero = -0.0
        
        # Verify they are separate bit patterns under the hood (e.g. sign bit is different)
        # We can extract the sign bit using float.hex or struct
        import struct
        pos_bits = struct.unpack('<Q', struct.pack('<d', pos_zero))[0]
        neg_bits = struct.unpack('<Q', struct.pack('<d', neg_zero))[0]
        
        # Sign bit is the most significant bit (63rd bit)
        pos_sign = (pos_bits >> 63) & 1
        neg_sign = (neg_bits >> 63) & 1
        
        # However, they must compare as EQUAL
        compare_equal = (pos_zero == neg_zero)
        success = compare_equal and (pos_sign == 0) and (neg_sign == 1)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=pos_zero,
            proof_value_right=neg_zero,
            execution_time_ns=0,
            details=(
                "Proves compliance of CPython floats with IEEE-754 negative zero specifications. "
                f"Binary representations differ in sign bits (positive sign: {pos_sign}, "
                f"negative sign: {neg_sign}), but evaluation asserts positive and negative zero are equal."
            )
        )


class MachineEpsilonProver(BaseProver):
    @property
    def name(self) -> str:
        return "Machine Epsilon Underflow Bound Prover"

    @property
    def paradigm(self) -> str:
        return "Numerical Analysis"

    def execute_proof(self) -> ProofResult:
        # Float epsilon
        eps = sys.float_info.epsilon
        
        # A value smaller than epsilon added to 1.0 might round to 1.0, but zero added is exactly 1.0.
        # Let's show that (1.0 + 0.0 == 1.0) holds, and that 0.0 is the true additive identity.
        one = 1.0
        zero = 0.0
        
        result_add = one + zero
        success = (result_add == one) and (zero == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=result_add,
            proof_value_right=one,
            execution_time_ns=0,
            details=(
                f"Asserts numerical identity at double-precision floating-point. "
                f"Verifies 1.0 + 0.0 evaluates to exactly {result_add}, which is identical "
                f"to 1.0. System float epsilon is {eps}."
            )
        )
