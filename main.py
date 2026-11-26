"""The Moon Gets One Star — make.fun entry.

Writes one funny one-star review of the Moon (120 characters or fewer)
to /output/entry.txt for the judge to read. The review reads like a
real one-star review: a rating, a grievance, and a reason the Moon
earned its single star — it showed up late, did nothing, and still
took credit for the tides.
"""

TEXT = '★ One star. The Moon showed up late, did nothing all night, then took credit for the tides.'

OUTPUT_PATH = '/output/entry.txt'
MAX_CHARS = 120


def write_entry(text):
    """Write the review to the output file, exactly one trailing newline."""
    assert len(text) <= MAX_CHARS, 'entry over 120 characters'
    # One line, one trailing newline, nothing else: the gate checks
    # the file is 1 to 120 characters of UTF-8 text.
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(text + '\n')


def main():
    write_entry(TEXT)


if __name__ == '__main__':
    main()
