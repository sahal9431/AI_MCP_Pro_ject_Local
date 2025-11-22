Python Playwright test (quick start)

From PowerShell in the `d:\A_I\AIAgentMCP\playwright` folder:

```powershell
# Install dependencies
python -m pip install -r requirements.txt
# Download browser binaries for Playwright
python -m playwright install
# Run the Python test(s)
pytest -q tests/test_login.py
```

Notes:
- The test uses `playwright.sync_api` and launches Chromium headless by default.
- If you want to run headed, set `headless=False` in `tests/test_login.py` or set the env var.
- If your Python is named differently (e.g. `py`), use that executable: `py -m pip ...`.
