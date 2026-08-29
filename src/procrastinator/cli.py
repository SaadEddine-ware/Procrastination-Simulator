import argparse
import signal
import sys

from procrastinator import ProcrastinationEngine


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Look busy while doing absolutely nothing."
    )
    parser.add_argument(
        "-d",
        "--duration",
        type=float,
        default=60,
        help="Maximum duration in seconds (default: 60)",
    )
    parser.add_argument(
        "-t",
        "--tasks",
        type=int,
        default=10,
        help="Number of fake tasks to run (default: 10)",
    )
    parser.add_argument(
        "--forever",
        action="store_true",
        help="Run indefinitely until Ctrl+C",
    )
    args = parser.parse_args()

    engine = ProcrastinationEngine(
        duration=args.duration if not args.forever else float("inf"),
        fake_tasks=args.tasks if not args.forever else 999999,
    )

    def _handle_sigint(*_):
        engine.stop()

    signal.signal(signal.SIGINT, _handle_sigint)
    engine.run()
    sys.exit(0)


if __name__ == "__main__":
    main()
