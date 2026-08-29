import random
import sys
import time

from procrastinator.tasks import random_task, random_progress_phrase


class ProcrastinationEngine:
    def __init__(self, duration: float = 60, fake_tasks: int = 10):
        self.duration = duration
        self.fake_tasks = fake_tasks
        self._start_time: float = 0.0
        self._running = False

    def run(self) -> None:
        self._start_time = time.monotonic()
        self._running = True
        self._print_header()

        try:
            for i in range(1, self.fake_tasks + 1):
                if not self._running:
                    break
                elapsed = time.monotonic() - self._start_time
                if elapsed >= self.duration:
                    break

                task = random_task()
                phrase = random_progress_phrase()
                self._render_task(i, task, phrase)
                delay = min(
                    random.uniform(1.5, 4.0),
                    (self.duration - elapsed) / (self.fake_tasks - i + 1),
                )
                if delay < 0.2:
                    break
                self._animate_progress(delay)
        except KeyboardInterrupt:
            self._print_interrupt()

        self._print_summary()

    def _print_header(self) -> None:
        print(" Procrastination Engine v1.0")
        print(" Running intensive background processes...\n")

    def _render_task(self, index: int, task: str, phrase: str) -> None:
        label = f"[{index:>2}/{self.fake_tasks}]"
        sys.stdout.write(f"\r{label} {task}...  ({phrase})")
        sys.stdout.flush()

    def _animate_progress(self, duration: float) -> None:
        bar_width = 30
        steps = 20
        for step in range(1, steps + 1):
            if not self._running:
                break
            fraction = step / steps
            filled = int(bar_width * fraction)
            bar = "█" * filled + "░" * (bar_width - filled)
            pct = int(fraction * 100)
            sys.stdout.write(f"\r  [{bar}] {pct}%")
            sys.stdout.flush()
            time.sleep(duration / steps)
        print()

    def _print_interrupt(self) -> None:
        print("\n\n Interrupted. Cleaning up resources...")
        time.sleep(0.5)
        print(" Done.\n")

    def _print_summary(self) -> None:
        elapsed = time.monotonic() - self._start_time
        print(f"\n Session complete: {elapsed:.1f}s of convincing productivity.")
        print(" (Nothing was actually accomplished.)\n")

    def stop(self) -> None:
        self._running = False
