from is_zero_zero.provers.base import BaseProver, ProofResult


class CPythonIntegerCacheProver(BaseProver):
    @property
    def name(self) -> str:
        return "CPython Small Integer Cache Singleton Prover"

    @property
    def paradigm(self) -> str:
        return "CPython Memory Architecture"

    def execute_proof(self) -> ProofResult:
        # Assign 0 through calculations to bypass simple parser folding
        a = 10 - 10
        b = 20 - 20
        
        # In CPython, small integers are cached, meaning they refer to the exact same memory address.
        identity_check = (a is b)
        success = identity_check and (a == 0) and (b == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=id(a),
            proof_value_right=id(b),
            execution_time_ns=0,
            details=(
                "Validates memory-level singleton caching in the CPython runtime. "
                "Calculated references 'a' and 'b' pointing to 0 are shown to reference "
                f"the identical heap address: {id(a)}."
            )
        )


class MemoryAddressComparisonProver(BaseProver):
    @property
    def name(self) -> str:
        return "Memory Address Equality Prover"

    @property
    def paradigm(self) -> str:
        return "Low-Level Identity"

    def execute_proof(self) -> ProofResult:
        left = 0
        right = 0
        
        addr_left = id(left)
        addr_right = id(right)
        
        success = (addr_left == addr_right)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=addr_left,
            proof_value_right=addr_right,
            execution_time_ns=0,
            details=(
                "Checks that calling id() on two zero literal instances yields "
                f"identical integer memory addresses: {addr_left} == {addr_right}."
            )
        )


class HashEqualityProver(BaseProver):
    @property
    def name(self) -> str:
        return "Integer Hash Invariance Prover"

    @property
    def paradigm(self) -> str:
        return "Information Theory"

    def execute_proof(self) -> ProofResult:
        left = 0
        right = 0
        
        hash_left = hash(left)
        hash_right = hash(right)
        
        success = (hash_left == hash_right) and (hash_left == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=hash_left,
            proof_value_right=hash_right,
            execution_time_ns=0,
            details=(
                "Computes the hash value of zero. In Python, hash(0) evaluates to 0. "
                f"Asserts that hash(0) == hash(0) is True. Hash value: {hash_left}."
            )
        )
