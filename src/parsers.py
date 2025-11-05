import re


def parse_people_table(text: str):
    header = "Name Age Position"
    result = re.search(header, text)
    if not result:
        return None

    table_beginning = text[result.end():]
    pattern = r"^([A-Z][a-z]+(?:\s+[A-Z]\.?)+\s+[A-Z][a-z]+)\s+(\d{1,3})\s+(.+)$"
    data = [tuple(header.split(" "))]

    for line in table_beginning.split('\n'):
        match = re.match(pattern, line)
        if not match:
            continue

        data.append(match.groups())

    return data


def parse_financial_table(text: str):
    content = extract_table_content(text)
    if not content:
        return None

    lines = content.split('\n')
    header, body = lines[0], lines[1:]
    years_pattern = r"(\d{4})"

    years = re.findall(years_pattern, header)
    cols = len(years)
    if cols < 1:
        raise Exception("Unexpected header in financial table")

    header = (" ", *years)
    data = [header]

    for line in body:
        line = line.strip()
        if not line:
            continue

        processed = process_line(line, cols)
        data.append(processed)

    return data


def extract_table_content(text: str):
    label = r"Year Ended December 31\,\s*"
    beginning = re.search(label, text)
    if not beginning:
        return None

    start = beginning.end()

    header_pattern = r"(\d{4}\s?)+"
    header = re.search(header_pattern, text[start:])
    if not header:
        return None

    footer = re.search(r"\n\n", text[start + header.end():])
    if not footer:
        return None

    end = beginning.end() + footer.start() + header.end()
    table_content = text[start:end]

    return table_content


def process_line(line: str, cols: int):
    # Optional symbol before number
    # Number with optional mantisa
    # Optional symbol after number
    num_pattern = r"[\s\(\$]?(\d+[\,\.]?\d*)[\)\%\s]?"
    numbers = re.findall(num_pattern, line)

    if not numbers or cols < 0:
        return line.strip(), None

    first_num = re.search(re.escape(numbers[0]), line)
    description = line[:first_num.start()].strip()

    description = re.sub(r'[\(\$\:]+\s*$', '', description).strip()
    numbers = [num.replace(',', '') for num in numbers]

    return description, *numbers
