import os

TEXT = "She deleted the test database, watched production stop responding, and realized the only backup was a screenshot in the incident channel."
LIMIT = 200


def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "the horror story is exactly one sentence"
    assert text.count(".") == 1 and text.endswith("."), "one sentence, one full stop, scare at the end"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
