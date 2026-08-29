import time
from procrastinator import ProcrastinationEngine
from procrastinator.tasks import TASK_CATEGORIES, random_task, random_progress_phrase


def test_categories_exist():
    assert len(TASK_CATEGORIES) >= 4
    for cat, tasks in TASK_CATEGORIES.items():
        assert len(tasks) >= 3
        for t in tasks:
            assert isinstance(t, str)
            assert len(t) > 5


def test_random_task_returns_string():
    for _ in range(100):
        task = random_task()
        assert isinstance(task, str)
        assert len(task) > 5


def test_random_phrase_returns_string():
    for _ in range(100):
        phrase = random_progress_phrase()
        assert isinstance(phrase, str)
        assert len(phrase) > 2


def test_engine_creates():
    engine = ProcrastinationEngine(duration=5, fake_tasks=3)
    assert engine.duration == 5
    assert engine.fake_tasks == 3
    assert not engine._running


def test_engine_run_completes():
    engine = ProcrastinationEngine(duration=2, fake_tasks=3)
    t0 = time.monotonic()
    engine.run()
    elapsed = time.monotonic() - t0
    assert elapsed >= 1.0
    assert elapsed < 10


def test_engine_stop():
    engine = ProcrastinationEngine(duration=999, fake_tasks=999)
    engine.stop()
    assert not engine._running
