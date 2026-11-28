from rich.console import Console
from rich.syntax import Syntax

console = Console()


def success(message):
    console.print(f"[SUCCESS] {message}", style="bold green")


def error(message):
    console.print(f"[ERROR] {message}", style="bold red")


def warning(message):
    console.print(f"[WARNING] {message}", style="bold yellow")


def info(message):
    console.print(f"[INFO] {message}", style="bold cyan")


def normal(message):
    console.print(message, style="white")


def show_diff(diff_output):
    syntax = Syntax(
            diff_output,
            "diff",
            theme="monokai",
            line_numbers=False
        )
    
    console.print(syntax)