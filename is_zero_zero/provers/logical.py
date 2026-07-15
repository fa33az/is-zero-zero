from is_zero_zero.provers.base import BaseProver, ProofResult


class BitwiseIdentityProver(BaseProver):
    @property
    def name(self) -> str:
        return "Bitwise Operator Identity Prover"

    @property
    def paradigm(self) -> str:
        return "Boolean Algebra"

    def execute_proof(self) -> ProofResult:
        and_op = 0 & 0
        or_op = 0 | 0
        xor_op = 0 ^ 0
        not_op = ~(-1)  # ~x is -x - 1, so ~(-1) is -(-1) - 1 = 1 - 1 = 0
        
        success = (and_op == 0 and or_op == 0 and xor_op == 0 and not_op == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=(and_op, or_op, xor_op, not_op),
            proof_value_right=(0, 0, 0, 0),
            execution_time_ns=0,
            details=(
                "Asserts binary operator sanity for integer zero. "
                f"Evaluates: (0 & 0)={and_op}, (0 | 0)={or_op}, (0 ^ 0)={xor_op}, (~(-1))={not_op}."
            )
        )


class BooleanEquivalenceProver(BaseProver):
    @property
    def name(self) -> str:
        return "Boolean Representation Reflexivity Prover"

    @property
    def paradigm(self) -> str:
        return "Propositional Logic"

    def execute_proof(self) -> ProofResult:
        # False is subclass of int in Python and is equal to 0.
        # Check reflexivity of False.
        left = False
        right = False
        
        # Verify both logical equivalence and numerical zero casting
        logic_eq = (left == right)
        int_eq = (int(left) == int(right))
        
        success = logic_eq and int_eq and (int(left) == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=left,
            proof_value_right=right,
            execution_time_ns=0,
            details=(
                "Evaluates Boolean equivalence. False represents numerical 0 in Python. "
                f"Asserts False == False is {logic_eq} and int(False) == int(False) is {int_eq}."
            )
        )


class DeMorganProver(BaseProver):
    @property
    def name(self) -> str:
        return "De Morgan Boolean Negation Prover"

    @property
    def paradigm(self) -> str:
        return "Mathematical Logic"

    def execute_proof(self) -> ProofResult:
        # De Morgan: not (A or B) == (not A) and (not B)
        # Let A = True, B = True.
        # Left side: not (True or True) -> not True -> False (0)
        # Right side: (not True) and (not True) -> False and False -> False (0)
        A = True
        B = True
        
        left_side = not (A or B)
        right_side = (not A) and (not B)
        
        success = (left_side == right_side) and (int(left_side) == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=int(left_side),
            proof_value_right=int(right_side),
            execution_time_ns=0,
            details=(
                "Validates De Morgan's Law: not (A or B) == (not A) and (not B) with A=True, B=True. "
                f"Left evaluates to {left_side} (0), Right evaluates to {right_side} (0)."
            )
        )
