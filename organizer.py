from pathlib import Path
import shutil
import logging
import json

logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename='file_organizer.log',
        filemode='a'
        )

config_path = Path('config.json')
if not config_path.exists():
    logging.error("❌ config.json not found")
    exit(1)

with open('config.json', 'r') as categories:
    data = json.load(categories)
    EXTENSIONS = data["categories"]

def file_organizer(dir):
    downloads = Path.home() / dir
    
    if not downloads.exists():
        logging.warning(f"❌ The {downloads} folder does not exist")
        return

    logging.info(f"📂 Organizing files in: {downloads}\n")
    moved_files = 0

    for file in downloads.iterdir():
        if not file.is_file():
            continue
        
        suffix = file.suffix.lower()

        dir_destination = None
        for category, extensions in EXTENSIONS.items():
            if suffix in extensions:
                dir_destination = category
                break

        if dir_destination is None:
            dir_destination = 'Others'

        destination_route = downloads / dir_destination
        destination_route.mkdir(exist_ok=True)

        try:
            shutil.move(str(file), str(destination_route / file.name))
            logging.info(f"✅ {file.name} → {dir_destination}/")
            moved_files += 1
        except Exception as e:
            logging.error(f"❌ {file.name}: {e}")
    
    logging.info(f"🎉 ¡Ready! {moved_files} files were moved")

if __name__ == "__main__":
    file_organizer("Downloads")

