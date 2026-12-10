import os, sys

TEXT = 'She deleted the test database, watched production stop responding, and realized the only backup was a screenshot in the incident channel.'
LIMIT = 200

def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text or LIMIT > 200, "one-line entries must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()

# Self-check: running this file validates the gate limits before writing.
