#!/usr/bin/env python3
"""Python entry point"""


def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello, {name}!"


def main() -> None:
    """Main function."""
    print("Hello, Python!")
    print(greet("World"))


if __name__ == "__main__":
    main()