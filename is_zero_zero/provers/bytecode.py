import ast
import dis
from is_zero_zero.provers.base import BaseProver, ProofResult


class CompilerFoldingProver(BaseProver):
    @property
    def name(self) -> str:
        return "CPython Peephole Compiler Optimizer Folding Prover"

    @property
    def paradigm(self) -> str:
        return "Compiler Theory"

    def execute_proof(self) -> ProofResult:
        # We define a function returning 0 == 0
        def prove_f():
            return 0 == 0
        
        # In modern CPython, the compiler compiles 0 == 0 directly to a constant True!
        # Let's inspect the code object's constants
        co_consts = prove_f.__code__.co_consts
        
        # Let's disassemble instructions to see if COMPARE_OP is present for the literals
        instructions = list(dis.get_instructions(prove_f))
        opnames = [instr.opname for instr in instructions]
        
        has_true = True in co_consts
        has_compare = any("COMPARE" in name for name in opnames)
        is_folded = has_true and not has_compare
        
        # Success is defined by the function evaluating to True under Python bytecode runtime execution
        success = (prove_f() is True)
        
        folding_status = "statically folded to True at compile-time" if is_folded else "evaluated at runtime via COMPARE_OP (no compiler folding)"
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=co_consts,
            proof_value_right=opnames,
            execution_time_ns=0,
            details=(
                "Proves that the CPython bytecode execution engine yields zero equivalence. "
                f"Compiled function 'def prove_f(): return 0 == 0' was {folding_status}. "
                f"Constants: {co_consts}, instructions: {opnames}."
            )
        )


class AbstractSyntaxTreeProver(BaseProver):
    @property
    def name(self) -> str:
        return "Abstract Syntax Tree (AST) Structural Match Prover"

    @property
    def paradigm(self) -> str:
        return "Grammar & Syntax Analysis"

    def execute_proof(self) -> ProofResult:
        expression = "0 == 0"
        
        # Parse expression to AST
        tree = ast.parse(expression, mode='eval')
        
        # Verify structure: Expression -> Compare(left=Constant(0), ops=[Eq], comparators=[Constant(0)])
        success = False
        details = ""
        if isinstance(tree, ast.Expression) and isinstance(tree.body, ast.Compare):
            left_node = tree.body.left
            ops = tree.body.ops
            comparators = tree.body.comparators
            
            if (isinstance(left_node, ast.Constant) and left_node.value == 0 and
                isinstance(ops[0], ast.Eq) and
                isinstance(comparators[0], ast.Constant) and comparators[0].value == 0):
                success = True
                details = (
                    "Abstract Syntax Tree parsed successfully. Proves that syntax parses as a "
                    "Comparison of Constants: Constant(0) compared with operator Eq() to Constant(0)."
                )
            else:
                details = f"AST parsed but structure did not match expectations: {ast.dump(tree)}"
        else:
            details = f"Failed to parse AST structure: {ast.dump(tree)}"
            
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=ast.dump(tree),
            proof_value_right="Expression(body=Compare(left=Constant(value=0), ops=[Eq()], comparators=[Constant(value=0)]))",
            execution_time_ns=0,
            details=details
        )
