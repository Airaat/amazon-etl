import gc
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, as_completed

import pandas as pd
from tqdm import tqdm
from pytesseract import image_to_string

from config import OUTPUT_DIR
from parsers import parse_people_table, parse_financial_table


OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def batch_generator(data, batch_size):
    for i in range(0, len(data), batch_size):
        yield i // batch_size, data[i: i + batch_size]


def create_directory(num, range_size):
    start = num * range_size
    end = (num + 1) * range_size
    path = OUTPUT_DIR / f"pages_{start}-{end}/"
    path.mkdir(exist_ok=True)
    return path


def export_table(data, dir):
    if data:
        df = pd.DataFrame(data)
        df.to_csv(dir, index=False)


def process_single_image(args):
    img, target_dir, num = args
    raw_text = image_to_string(img)
    if not raw_text:
        return None

    text_path = target_dir / f"{num:02d}.txt"
    text_path.write_text(raw_text)

    results = {}

    people = parse_people_table(raw_text)
    if people:
        results["people"] = people

    finance = parse_financial_table(raw_text)
    if finance:
        results["finance"] = finance

    return results, target_dir, num


def save_results(args):
    results, target_dir, num = args

    if results.get("people"):
        people_path = target_dir / f"people-{num:02d}.csv"
        export_table(results.get("people"), people_path)

    if results.get("finance"):
        finance_path = target_dir / f"finance-{num:02d}.csv"
        export_table(results.get("finance"), finance_path)


def process_images(data, batch_size=32, max_workers=None):
    if max_workers is None:
        max_workers = multiprocessing.cpu_count() - 1

    total = len(data)
    with tqdm(
        total=total,
        desc="Processing PDF pages",
        unit="page",
        bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]",
    ) as main_pbar:

        for idx, batch in batch_generator(data, batch_size):
            dir = create_directory(idx, batch_size)
            args = [(img, dir, i + batch_size * idx) for i, img in enumerate(batch)]

            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                future_to_arg = {
                    executor.submit(process_single_image, arg): arg for arg in args
                }

                for future in as_completed(future_to_arg):
                    result = future.result()
                    if result:
                        save_results(result)
                    main_pbar.update(1)

            del batch
            gc.collect()
