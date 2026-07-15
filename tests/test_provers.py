import pytest
from is_zero_zero.engine import VerificationEngine
from is_zero_zero.provers.base import BaseProver


def test_prover_discovery():
    engine = VerificationEngine()
    # We expect a good set of provers to be loaded (we implemented 25 subclasses)
    assert len(engine.provers) >= 20, f"Expected at least 20 provers, found {len(engine.provers)}"


def test_all_provers_prove_zero_equivalence():
    engine = VerificationEngine()
    results = engine.run_all()
    
    for r in results:
        assert r.success is True, f"Prover '{r.prover_name}' failed to prove 0 == 0! Details: {r.details}"


def test_engine_summary():
    engine = VerificationEngine()
    results = engine.run_all()
    summary = engine.generate_summary(results)
    
    assert summary["total_proofs"] == len(results)
    assert summary["successful_proofs"] == len(results)
    assert summary["failed_proofs"] == 0
    assert summary["success_rate_percent"] == 100.0
    assert summary["total_execution_time_ms"] > 0
    assert "Arithmetic" in summary["paradigms_covered"]
    assert "Thermodynamics" in summary["paradigms_covered"]
