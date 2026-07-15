import numpy as np
import scipy.stats as stats
from is_zero_zero.provers.base import BaseProver, ProofResult


class HypothesisTestingProver(BaseProver):
    @property
    def name(self) -> str:
        return "Two-Sample Kolmogorov-Smirnov Distribution Identity Prover"

    @property
    def paradigm(self) -> str:
        return "Mathematical Statistics"

    def execute_proof(self) -> ProofResult:
        # Generate two identical populations of zeros
        size = 100
        pop_left = np.zeros(size)
        pop_right = np.zeros(size)
        
        # To avoid degenerate NaN standard deviations in a t-test,
        # we can verify them using the Kolmogorov-Smirnov test which measures
        # if two samples come from the same continuous distribution.
        # However, since they are constant discrete distributions, KS statistic should be 0.0,
        # and the p-value should be 1.0 (indicating 100% probability of identical distributions).
        ks_stat, p_value = stats.ks_2samp(pop_left, pop_right)
        
        # Verify means are identical
        mean_left = np.mean(pop_left)
        mean_right = np.mean(pop_right)
        
        success = bool(ks_stat == 0.0 and p_value == 1.0 and mean_left == mean_right)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=float(mean_left),
            proof_value_right=float(mean_right),
            execution_time_ns=0,
            details=(
                "Performs a two-sample Kolmogorov-Smirnov test on two independent zero-valued vectors "
                f"of size {size}. KS-statistic: {ks_stat}, p-value: {p_value}. "
                "The null hypothesis (that both samples are drawn from the same distribution) cannot be "
                f"rejected. Sample mean left: {mean_left}, mean right: {mean_right}."
            )
        )


class VarianceZeroProver(BaseProver):
    @property
    def name(self) -> str:
        return "Zero-Variance Constant Identity Prover"

    @property
    def paradigm(self) -> str:
        return "Statistical Moments"

    def execute_proof(self) -> ProofResult:
        # A constant distribution has a variance of exactly 0.
        # Let's verify that a dataset comprising zeroes has variance of 0.
        data = np.zeros(50)
        variance = np.var(data)
        std_dev = np.std(data)
        
        success = bool(variance == 0.0 and std_dev == 0.0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=float(variance),
            proof_value_right=0.0,
            execution_time_ns=0,
            details=(
                "Computes the second statistical moment (variance) of a zero-filled array. "
                f"Evaluated variance: {variance}, standard deviation: {std_dev}. "
                "A variance of 0 proves that all elements are identical to the mean, which is 0."
            )
        )
