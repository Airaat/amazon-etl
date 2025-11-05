import re
from functools import lru_cache


HEADER_PATTERN_PERSON = re.compile(r"Name Age Position")
PERSON_PATTERN = re.compile(
    r"^([A-Z][a-z]+(?:\s+[A-Z]\.?)+\s+[A-Z][a-z]+)\s+(\d{1,3})\s+(.+)$"
)
YEARS_PATTERN = re.compile(r"(\d{4})")
TABLE_LABEL_PATTERN = re.compile(r"Year Ended December 31\,\s*")
HEADER_PATTERN_FINANCE = re.compile(r"(\d{4}\s?)+")
NUM_PATTERN = re.compile(r"[\s\(\$]?(\d+[\,\.]?\d*)[\)\%\s]?")
FOOTER_PATTERN = re.compile(r"\n\n")
CLEAN_DESCRIPTION_PATTERN = re.compile(r"[\(\$\:]+\s*$")


@lru_cache(maxsize=100)
def clean_number(num_str):
    return num_str.replace(",", "")


def parse_people_table(text: str):
    result = HEADER_PATTERN_PERSON.search(text)
    if not result:
        return None

    table_beginning = text[result.end():]
    data = [("Name", "Age", "Position")]

    for line in table_beginning.split("\n"):
        match = PERSON_PATTERN.match(line)
        if match:
            data.append(match.groups())

    return data if len(data) > 1 else None


def parse_financial_table(text: str):
    content = extract_table_content(text)
    if not content:
        return None

    lines = content.split("\n")
    if not lines:
        return None

    header, body = lines[0], lines[1:]
    years = YEARS_PATTERN.findall(header)
    cols = len(years)

    if cols < 1:
        return None

    data = [(" ", *years)]

    for line in body:
        line = line.strip()
        if not line:
            continue

        processed = process_line(line, cols)
        data.append(processed)

    return data if len(data) > 1 else None


def extract_table_content(text: str):
    beginning = TABLE_LABEL_PATTERN.search(text)
    if not beginning:
        return None

    start = beginning.end()
    header = HEADER_PATTERN_FINANCE.search(text[start:])
    if not header:
        return None

    footer = FOOTER_PATTERN.search(text[start + header.end():])
    if not footer:
        return None

    end = beginning.end() + footer.start() + header.end()
    return text[start:end]


def process_line(line: str, cols: int):
    numbers = NUM_PATTERN.findall(line)

    if not numbers or cols < 0:
        return line.strip(), None

    first_num_pos = line.find(numbers[0])
    if first_num_pos == -1:
        return line.strip(), None

    description = line[:first_num_pos].strip()
    description = CLEAN_DESCRIPTION_PATTERN.sub("", description).strip()

    cleaned_numbers = tuple(clean_number(num) for num in numbers)

    return (description,) + cleaned_numbers
