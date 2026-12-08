"""Print a small synthetic feedback summary."""

from . import summarize


def main() -> None:
    samples = ["The setup was easy", "The page is slow", "It works"]
    print(summarize(samples))


if __name__ == "__main__":
    main()
