from typing import List
from is_zero_zero.provers.base import BaseProver, ProofResult
import is_zero_zero.provers  # Ensures subclasses are registered


class VerificationEngine:
    """
    Orchestration suite to execute, compile, and analyze all mathematical
    and logical proof schemes.
    """

    def __init__(self):
        # Dynamically discover all concrete classes inheriting from BaseProver
        self.provers: List[BaseProver] = []
        for cls in BaseProver.__subclasses__():
            # Exclude abstract classes if any, though all registered are concrete
            try:
                self.provers.append(cls())
            except TypeError:
                pass

    def run_all(self) -> List[ProofResult]:
        """
        Executes all discovered provers and returns their proof assertions.
        """
        results = []
        for prover in self.provers:
            results.append(prover.run())
        return results

    def generate_summary(self, results: List[ProofResult]) -> dict:
        """
        Aggregates proof results into high-level analytical performance summary.
        """
        total_time_ns = sum(r.execution_time_ns for r in results)
        successful_proofs = sum(1 for r in results if r.success)
        total_proofs = len(results)
        
        paradigms = {}
        for r in results:
            paradigms[r.paradigm] = paradigms.get(r.paradigm, 0) + 1

        return {
            "total_proofs": total_proofs,
            "successful_proofs": successful_proofs,
            "failed_proofs": total_proofs - successful_proofs,
            "total_execution_time_ms": total_time_ns / 1_000_000.0,
            "success_rate_percent": (successful_proofs / total_proofs * 100) if total_proofs > 0 else 0,
            "paradigms_covered": paradigms
        }
