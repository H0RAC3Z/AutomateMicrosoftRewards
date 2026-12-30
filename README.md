# Automate Microsoft Rewards

## What the code does

[`main.py`](./main.py) opens Microsoft Edge with a dedicated Selenium profile, visits Bing, and performs 60 generated searches. Each search is assembled by choosing one phrase from each of four word lists, typed character by character with a small random delay, and submitted before waiting five seconds for the next search. The browser is closed in a `finally` block when the run finishes or fails.

The dedicated profile is separate from your normal Edge profile. On the first run, sign in to the Microsoft account used for Rewards in the automated Edge window, and that session is stored in the dedicated profile for later runs.

## Quick Start
Normal Edge windows and tabs can remain open because the script uses a separate Edge profile. If the automated profile is already in use, close the previous automated run before trying again.   
USE AT YOUR OWN RISK, BOT SEARCHES ARE AGAINST TOS.

### Requirements
- Python 3.9 or newer, with `pip` available. The project does not currently pin a Python or Selenium version.
- Microsoft Edge installed and signed in to the Microsoft account you want to use.
- Network access on the first run so Selenium Manager can obtain a compatible Edge WebDriver if one is not already available.

### 1. Clone the Repository
Clone the project to your local machine.

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
```   
Then activate virtual environment:   
```bash
source venv/bin/activate        # macOS/Linux
```   
Or
```bash
venv\Scripts\activate          # Windows Command Prompt
```   
Or
```bash
venv\Scripts\Activate.ps1      # Windows PowerShell
```

### 3. Install dependencies
```bash
pip install selenium
```

### 4. Run
```bash
python main.py
```

On Linux, the dedicated profile is stored under `$XDG_CONFIG_HOME` or `~/.config`. On Windows, it is stored under `%LOCALAPPDATA%` (normally `C:\Users\<you>\AppData\Local`). The directory is created automatically.

## Linux and Windows compatibility

The code is intended to work on both Linux and Windows:

- It uses `pathlib` and platform-aware profile locations instead of a hard-coded path.
- Selenium Manager locates or downloads the matching Edge WebDriver on supported systems.
- The virtual-environment activation command differs between shells, so use the command for your platform shown above.


