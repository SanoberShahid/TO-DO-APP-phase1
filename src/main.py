"""
Entry point for the Todo CLI Application.
"""
from cli.cli_interface import CLIInterface


def main():
    """Main function to start the CLI application."""
    cli = CLIInterface()
    cli.run()


if __name__ == "__main__":
    main()