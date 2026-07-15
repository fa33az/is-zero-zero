import sys
import time
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from is_zero_zero.engine import VerificationEngine

console = Console()


def run_verification_cli():
    console.print(Panel(
        Text("IS-ZERO-ZERO VERIFICATION SUITE\n"
             "An Overengineered Multi-Paradigm Assertive Proof System", 
             justify="center", style="bold cyan"),
        subtitle="Version 0.1.0",
        border_style="cyan"
    ))
    
    with console.status("[bold green]Initializing mathematical constraints...", spinner="dots") as status:
        time.sleep(0.5)
        engine = VerificationEngine()
        status.update("[bold green]Executing multi-paradigm verification provers...")
        results = engine.run_all()
        summary = engine.generate_summary(results)
        time.sleep(0.5)

    # Output Table
    table = Table(title="Proof Execution Log", border_style="dim", header_style="bold magenta")
    table.add_column("Paradigm", style="cyan")
    table.add_column("Prover Strategy", style="white")
    table.add_column("Left Val", style="yellow", justify="right")
    table.add_column("Right Val", style="yellow", justify="right")
    table.add_column("Status", justify="center")
    table.add_column("Time (us)", justify="right", style="green")

    for r in results:
        status_text = "[bold green]PASS[/bold green]" if r.success else "[bold red]FAIL[/bold red]"
        time_us = r.execution_time_ns / 1000.0
        
        # String representations for values to fit neatly in table
        left_str = str(r.proof_value_left)
        if len(left_str) > 20:
            left_str = left_str[:17] + "..."
        right_str = str(r.proof_value_right)
        if len(right_str) > 20:
            right_str = right_str[:17] + "..."

        table.add_row(
            r.paradigm,
            r.prover_name,
            left_str,
            right_str,
            status_text,
            f"{time_us:.2f}"
        )

    console.print(table)
    console.print()

    # Detailed report section
    console.print("[bold yellow]Mathematical Details & Explanations:[/bold yellow]")
    for idx, r in enumerate(results, 1):
        status_symbol = "PASS" if r.success else "FAIL"
        status_color = "green" if r.success else "red"
        console.print(f"[{status_color}][{status_symbol}][/{status_color}] [bold white]{idx}. {r.prover_name}[/bold white] ({r.paradigm})")
        console.print(f"   [dim]{r.details}[/dim]\n")

    # Summary Panel
    summary_text = (
        f"[bold white]Total Assertions Tested :[/bold white] {summary['total_proofs']}\n"
        f"[bold green]Assertions Successful   :[/bold green] {summary['successful_proofs']}\n"
        f"[bold red]Assertions Failed       :[/bold red] {summary['failed_proofs']}\n"
        f"[bold white]Overall Success Rate    :[/bold white] [bold green]{summary['success_rate_percent']:.1f}%[/bold green]\n"
        f"[bold white]Cumulative Time         :[/bold white] {summary['total_execution_time_ms']:.4f} ms\n\n"
        "[bold cyan]Paradigms Validated:[/bold cyan]\n"
    )
    for paradigm, count in summary["paradigms_covered"].items():
        summary_text += f" - {paradigm}: {count} proofs\n"

    console.print(Panel(
        summary_text,
        title="Verification Summary",
        border_style="green" if summary["failed_proofs"] == 0 else "red"
    ))
    
    if summary["failed_proofs"] > 0:
        console.print("[bold red]CRITICAL EXCEPTION: Fundamental arithmetic consistency is broken![/bold red]")
        sys.exit(1)
    else:
        console.print("[bold green]SUCCESS: Mathematical consistency of zero remains intact. (0 == 0 proved)[/bold green]")
        sys.exit(0)


def main():
    try:
        run_verification_cli()
    except KeyboardInterrupt:
        console.print("\n[bold red]Verification aborted by user.[/bold red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
