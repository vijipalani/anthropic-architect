# Step 2: Tools setup

- [x] Python 3.10 or later (3.13, in the `.venv` folder of this study folder)
- [x] `pip install pydantic` (needed by lab 3)
- [x] Claude Code installed and signed in: https://code.claude.com/docs/en/overview
- [x] A throwaway git repository to experiment in (`C:\Dev\ccar-sandbox`)
- [x] Optional: `pip install anthropic`
- [ ] Optional: an Anthropic API key, for the "go live" part of the labs. API usage is billed separately.

Check it works, from inside `05_labs/lab1_support_agent`:

    ../../.venv/Scripts/python.exe check.py --solution

You should see every check pass. Without `--solution` they fail, because that code is yours to write.

## Running commands on this PC
Use a PowerShell window. `python3` does not work here, so the notes use the Python inside `.venv`. Run each command from inside its own folder, for example `05_labs/lab1_support_agent` or `06_practice_questions`.

`.venv` is not uploaded to GitHub. To recreate it on another Windows computer, run this from the study folder:

    py -m venv .venv
    .venv/Scripts/python.exe -m pip install pydantic anthropic
