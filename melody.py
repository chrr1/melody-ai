import typer

from commands.login import login

app = typer.Typer()

app.command()(login)

if __name__ == "__main__":
    app()
    