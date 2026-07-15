import numpy as np
from is_zero_zero.provers.base import BaseProver, ProofResult


class NeuralNetworkIdentityProver(BaseProver):
    @property
    def name(self) -> str:
        return "Single-Neuron Feedforward Network Convergence Prover"

    @property
    def paradigm(self) -> str:
        return "Machine Learning & Connectionism"

    def execute_proof(self) -> ProofResult:
        # Objective: Train a neuron y = w*x + b to learn f(x) = 0 * x = 0
        # Generate training dataset: inputs random, targets are all 0
        np.random.seed(42)
        X = np.random.uniform(-1, 1, (200, 1))
        y = np.zeros((200, 1))
        
        # Initialize weights and bias
        w = 1.5
        b = -0.5
        lr = 0.05
        epochs = 500
        
        # Training loop (Gradient Descent)
        for _ in range(epochs):
            # Forward pass
            predictions = X * w + b
            # Loss (MSE)
            # Grad of loss w.r.t weights and bias
            error = predictions - y
            dw = (2 / len(X)) * np.sum(error * X)
            db = (2 / len(X)) * np.sum(error)
            
            # Update parameters
            w -= lr * dw
            b -= lr * db
            
        # Evaluate model with input x = 0
        test_input_1 = 0.0
        prediction_1 = test_input_1 * w + b
        
        test_input_2 = 0.0
        prediction_2 = test_input_2 * w + b
        
        # Success if predictions are very close to 0 and equal to each other
        success = bool(np.isclose(prediction_1, 0.0, atol=1e-3) and np.isclose(prediction_2, 0.0, atol=1e-3))
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=float(prediction_1),
            proof_value_right=float(prediction_2),
            execution_time_ns=0,
            details=(
                "Trains a single-layer linear neural network with gradient descent to learn "
                "the zero mapping. After convergence, the model weights evaluate to "
                f"w: {w:.6f}, bias: {b:.6f}. Evaluating model at x=0 yields prediction: {prediction_1:.6f}. "
                "The converged state verifies 0 == 0 within machine learning tolerances."
            )
        )
