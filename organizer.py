from pathlib import Path
import shutil

EXTENSIONS = {
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx'],
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.webm'],
    'Audio': ['.mp3', '.wav', '.flac', '.m4a', '.ogg'],
    'Tablets': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp'],
}

def file_organizer(dir):
    downloads = Path.home() / dir
    
    if not downloads.exists():
        print(f"❌ The {downloads} folder does not exist")
        return

    print(f"📂 Organizing files in: {downloads}\n")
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
            print(f"✅ {file.name} → {dir_destination}/")
        except Exception as e:
            print(f"❌ {file.name}: {e}")
    
    print(f"\n🎉 ¡Ready! {moved_files} files were moved")

if __name__ == "__main__":
    file_organizer("Downloads")
    

