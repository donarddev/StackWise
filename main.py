"""Application entrypoint for StackWise AI."""

from stackwise_ai.bootstrap import create_app


def main() -> None:
    """Start StackWise AI desktop/web app."""
    create_app()


if __name__ == "__main__":
    main()
