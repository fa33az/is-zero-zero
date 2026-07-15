from is_zero_zero.provers.base import BaseProver, ProofResult


class BrainfuckInterpreterProver(BaseProver):
    @property
    def name(self) -> str:
        return "Trivial Brainfuck Program Interpreter Prover"

    @property
    def paradigm(self) -> str:
        return "Esoteric Programming Languages (Esolangs)"

    def execute_proof(self) -> ProofResult:
        # A Brainfuck program to output a null byte (0).
        # We increment a cell to 5, then loop decrementing it to 0, then output (.).
        # Program: +++++[-].
        program = "+++++[-]."
        
        def interpret_bf(code: str) -> list:
            tape = [0] * 1000
            ptr = 0
            code_ptr = 0
            output = []
            
            # Match brackets
            stack = []
            bracket_map = {}
            for i, char in enumerate(code):
                if char == '[':
                    stack.append(i)
                elif char == ']':
                    if stack:
                        start = stack.pop()
                        bracket_map[start] = i
                        bracket_map[i] = start
            
            while code_ptr < len(code):
                cmd = code[code_ptr]
                if cmd == '+':
                    tape[ptr] = (tape[ptr] + 1) % 256
                elif cmd == '-':
                    tape[ptr] = (tape[ptr] - 1) % 256
                elif cmd == '>':
                    ptr = (ptr + 1) % len(tape)
                elif cmd == '<':
                    ptr = (ptr - 1) % len(tape)
                elif cmd == '.':
                    output.append(tape[ptr])
                elif cmd == '[':
                    if tape[ptr] == 0:
                        code_ptr = bracket_map[code_ptr]
                elif cmd == ']':
                    if tape[ptr] != 0:
                        code_ptr = bracket_map[code_ptr]
                code_ptr += 1
            return output

        output_bytes = interpret_bf(program)
        success = bool(len(output_bytes) == 1 and output_bytes[0] == 0)
        
        return ProofResult(
            prover_name=self.name,
            paradigm=self.paradigm,
            success=success,
            proof_value_left=output_bytes[0] if output_bytes else None,
            proof_value_right=0,
            execution_time_ns=0,
            details=(
                "Executes Brainfuck program '+++++[-].' on a custom interpreter. "
                f"The program increments the cell value, enters a loop to decrement it back to zero, "
                f"and outputs the cell state. Output byte stream: {output_bytes}."
            )
        )
