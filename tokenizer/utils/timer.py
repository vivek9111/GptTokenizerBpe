import time
from contextlib import contextmanager

from tokenizer.utils.logger import get_logger

logger = get_logger("timer")


@contextmanager
def timer(label="Operation"):
    """Context manager that logs elapsed time for a block of code."""
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    logger.info(f"{label} completed in {elapsed:.4f}s")
