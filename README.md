# Download Manager

A tool that automatically organizes the files in your Downloads folder every night.

## Overview
Files downloaded from browsers (e.g., Google Chrome) are automatically sorted and moved into specific subfolders based on their extensions after a set period of time (default is 24 hours).

## File Structure
- `main.py` : The main script that performs the file organization.
- `config.json` : Manages the classification rules and settings.
- `setup_task.bat` : A batch file to register daily automatic execution to Windows Task Scheduler.
- `cancel_task.bat` : A batch file to cancel (remove) the scheduled task.
- `logs/` : Directory where execution logs are stored.

## How to Use

### 1. Manual Execution & Testing
If you want to test the tool with the files currently in your Downloads folder, run the following command in Command Prompt or run `main.py` manually.

```bash
python main.py
```
> *Note: If you change `delay_hours` to 0 in `config.json`, newly downloaded files will become targets for organization immediately.

### 2. Rule Customization
Open `config.json` to customize the behavior to your liking.
- `delay_hours` : Sets how many hours must pass after a file's download time before it becomes a target for moving.
- `extensions_mapping` : Lists the "Folder Name" and its corresponding "list of extensions". If you want to add a new extension, append it here.

### 3. Registering / Canceling Automatic Execution (Task Scheduler)
- **Start automatic execution**: Run `setup_task.bat`. The tool will automatically run every day at 03:00 AM.
- **Stop automatic execution**: Run `cancel_task.bat`. The nightly scheduled task will be removed.

> If you wish to change the execution time (if needed), open the "Task Scheduler" app on Windows, find "DownloadManager", and change the time from the "Triggers" tab.
