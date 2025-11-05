from pathlib import Path
import pandas as pd
from pytesseract import image_to_string
from parsers import parse_people_table, parse_financial_table


def batch_generator(data, batch_size=32):
    for i in range(0, len(data), batch_size):
        yield i // batch_size, data[i : i + batch_size]


def create_directory(num, range_size):
    start = num * range_size
    end = (num + 1) * range_size
    path = Path(f"pages_{start}-{end}/")
    path.mkdir(exist_ok=True)
    return path


def export_table(data, dir):
    df = pd.DataFrame(data)
    df.to_csv(dir)


def process_image(img, target_dir, num):
    raw_text = image_to_string(img)
    if not raw_text:
        return

    text_path = target_dir / f"{num:02d}.txt"
    text_path.write_text(raw_text)

    people = parse_people_table(raw_text)
    if people:
        people_path = target_dir / f"people-{num:02d}.csv"
        export_table(people, people_path)

    finance = parse_financial_table(raw_text)
    if finance:
        finance_path = target_dir / f"finance-{num:02d}.csv"
        export_table(finance, finance_path)


def process_images(data, batch_size=32):
    for idx, batch in batch_generator(data):
        dir = create_directory(idx, batch_size)
        for num, img in enumerate(batch):
            num += batch_size * idx
            process_image(img, dir, num)
