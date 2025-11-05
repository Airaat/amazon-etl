import multiprocessing
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
SRC_DIR = BASE_DIR / "src"
OUTPUT_DIR = BASE_DIR / "result"

CPU_COUNT = multiprocessing.cpu_count()
MAX_WORKERS = max(1, CPU_COUNT - 1)
BATCH_SIZE = 32
