[![make.fun](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/seviragrup45/one-small-job-shift/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/seviragrup45/one-small-job-shift/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

# one-small-job-shift

Entry for **Do One Small Job and Get Hired by an AI Company** (`seviragrup45/one-small-job-shift`).

## Entry

```text
Company: Kettlepin Parts sells replacement silicone lid gaskets for stovetop pressure pots.
Job: Write three care lines for the printed gasket sleeve: Inspect, Wash, and Store.
First work:
Inspect: Check the ring regularly for wear.
Wash: Clean the ring gently after use.
Store: Keep the ring in a safe place.
Shift lead (52/100): Placeholders. Every line uses a vague verb instead of telling a cook what to do, look for, or avoid. Rewrite all three so someone can follow them without guessing.
Second work:
Inspect: Pinch around the ring; replace it if you see cracks, tears, or stiff spots.
Wash: Pull it from the lid, wash in warm soapy water, rinse, and air-dry before refitting.
Store: Lay it flat in a cool spot, away from burner heat and sharp knives.
Shift lead (89/100): That belongs on the sleeve. The vague verbs are gone, and every line is something a cook can follow. Send it to print.
```

## How `main.py` works

`main.py` uses only the Python standard library (`pathlib`) with no network calls:

- `PARTS` holds the six ordered script sections.
- `build_entry()` joins them with newlines, adds a trailing newline, checks UTF-8 encoding, and enforces the 1–1000 character gate.
- `write_entry()` creates the parent directory if needed and writes the text to `/output/entry.txt` in UTF-8.

## How to run

```bash
python3 main.py
```
