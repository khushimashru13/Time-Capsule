# Time Capsule – Letters to Your Future Self

## Files
- `time_capsule.py` – menu-driven Python application
- `capsules.json` – sample saved capsule data
- `screenshots/` – sample program-output screenshots

## Run
1. Install Python 3.
2. Keep `time_capsule.py` and `capsules.json` in the same folder.
3. Open a terminal in that folder.
4. Run: `python time_capsule.py`

The program automatically saves changes to `capsules.json`. Unlock status is checked
against the current date each time the program runs or a capsule is opened.

**Note:** This is an application-level lock only. Anyone who opens `capsules.json`
can read the stored messages, so do not save confidential information.
