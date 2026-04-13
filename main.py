import os
import click
from dotenv import load_dotenv
from bot.refactorer import CodeRefactorer

load_dotenv()

@click.group()
def cli():
    """The Clean Code Bot - Automated Refactoring CLI"""
    pass

@cli.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--output', '-o', help='Path to save the refactored code (optional)')
@click.option('--show-analysis', is_flag=True, help='Display the logical analysis step')
def refactor(file_path, output, show_analysis):
    """Refactor a code file using Groq and CoT."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        click.echo("Error: GROQ_API_KEY environment variable not found.", err=True)
        return

    try:
        with open(file_path, 'r') as f:
            code = f.read()

        refactorer = CodeRefactorer(api_key)
        
        click.echo(f"Processing {file_path}...")
        analysis, refactored = refactorer.refactor(code)

        if show_analysis:
            click.echo("\n--- ANALYSIS ---")
            click.echo(analysis)
            click.echo("----------------\n")

        if output:
            with open(output, 'w') as f:
                f.write(refactored)
            click.echo(f"Refactored code saved to: {output}")
        else:
            click.echo("\n--- REFACTORED CODE ---")
            click.echo(refactored)
            click.echo("----------------------")

    except Exception as e:
        click.echo(f"Error during refactoring: {e}", err=True)

if __name__ == '__main__':
    cli()
