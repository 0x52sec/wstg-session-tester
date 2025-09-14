
import click

@click.command()
@click.option("--target", required=True, help="Base URL, e.g., https://app.local")
@click.option("--auth", help="Auth scheme: bearer:TOKEN or cookie:NAME=VALUE", default=None)
def main(target, auth):
    """Minimal stub CLI. Implement probes under src/wstg_session_tester/modules/."""
    click.echo(f"[wstg] Target: {target}")
    if auth:
        click.echo(f"[wstg] Auth: {auth.split(':',1)[0]} (redacted)")
    click.echo("[wstg] 🚧 Modules not implemented yet — scaffold ready.")
