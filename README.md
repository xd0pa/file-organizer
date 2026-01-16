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
python3 organizer.py
```
## Configuration
Edit `config.json` to customize categories and extensions.

## Logs
All operations are recorded in `file_organizer.log`
