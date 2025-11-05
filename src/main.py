#!/usr/bin/env python
import sys
from pdf2image import convert_from_path
from etl import process_images
from config import BATCH_SIZE, MAX_WORKERS

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(f'Usage: {sys.argv[0]} <path_to_pdf>')
        exit(1)

    path = sys.argv[1]
    imgs = convert_from_path(path)
    process_images(imgs,
                   batch_size=BATCH_SIZE,
                   max_workers=MAX_WORKERS)
