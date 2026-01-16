# File Organizer

Automatic file organizer by extension type.

## Features
- ✅ Organize files by type (PDF, images, videos, etc.)
- ✅ Customizable configuration via `config.json`
- ✅ Logging system to track operations
- ✅ Intelligent handling of duplicate files (automatic renaming)
- ✅ Desktop notifications upon completion
- ✅ Robust error handling

## Dependencies
- `plyer` - For desktop notifications
- `python-dbus` - Required for notifications on Linux

## Use
```bash
# Normal mode
python organizer.py

# See what you would do without moving files
python organizer.py --dry-run

# Organize another folder
python organizer.py --folder ~/Documents

# Use other settings
python organizer.py --config custom_config.json

# See all options
python organizer.py --help
```
## Configuration
Edit `config.json` to customize categories and extensions.

## Logs
All operations are recorded in `file_organizer.log`
