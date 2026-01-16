from pathlib import Path
from plyer import notification
import shutil
import logging
import json
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--folder', '-f', type=str, default='Downloads', help='--folder /home/user/yourFolder         Organize another folder')
parser.add_argument('--dry-run', action='store_true', default=False, help='Show example')
parser.add_argument('--config', '-c', type=str, default='config.json', help='--config /home/user/yourConfig.json            Use another config.json')
args = parser.parse_args()

logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename='file_organizer.log',
        filemode='a'
        )

config_path = Path(args.config)
if not config_path.exists():
    logging.error("❌ config.json not found")
    exit(1)

with open(args.config, 'r') as categories:
    data = json.load(categories)
    EXTENSIONS = data["categories"]

def get_unique_filename(route):
    if not route.exists():
        return route

    dir = route.parent
    name = route.stem
    suffix = route.suffix

    counter = 1
    while True:
        new_name = f'{name}_{counter}{suffix}'
        new_route = dir / new_name
        
        if not new_route.exists():
            return new_route

        counter += 1

def file_organizer(dir, dry_run=False):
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
            if dry_run:
                logging.info(f"[DRY-RUN] Se movería {file.name} → {dir_destination}/")
            else:
                route = destination_route / file.name
                final_route = get_unique_filename(route)
                shutil.move(str(file), str(final_route))
                logging.info(f"✅ {final_route.name} → {dir_destination}/")
                moved_files += 1
        except Exception as e:
            logging.error(f"❌ {file.name}: {e}")
    
    if moved_files == 0:
        logging.info(f"{moved_files} files were moved\n")
    elif moved_files == 1:
        logging.info(f"🎉 ¡Ready! {moved_files} file were moved\n")
    else:
        logging.info(f"🎉 ¡Ready! {moved_files} files were moved\n")
    
    if dry_run:
        notification.notify(
            title="File Organizer [DRY-RUN]",
            message="Simulación completada. Revisa el log.",
            timeout=3
            )
    else:
        notification.notify(
            title="File Organizer",
            message=f"✅ {moved_files} archivos organizados",
            timeout=3
            )


if __name__ == "__main__":
    file_organizer(args.folder, dry_run=args.dry_run)

