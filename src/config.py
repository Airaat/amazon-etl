import multiprocessing
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
SRC_DIR = BASE_DIR / 'src'
TMP_DIR = BASE_DIR / 'tmp'

CPU_COUNT = multiprocessing.cpu_count()
MAX_WORKERS = max(1, CPU_COUNT - 1)
BATCH_SIZE = 32
