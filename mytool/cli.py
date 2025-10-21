import typer
from rich import print

from mytool.core import run
from mytool import __version__
app = typer.Typer(help="Abbas's automation CLI.")

@app.command()
def hello(name: str = "Abbas"):
    """Say hello and demo retries/logging/env."""
    try:
        res = run(name)
        print(f"[bold green]OK:[/bold green] {res}")
    except Exception as e:
        print(f"[bold red]FAILED:[/bold red] {e}")
        raise typer.Exit(code=1)
    
@app.command()
def version():
    print(__version__)

    if __name__ == "__main__":
        app()
