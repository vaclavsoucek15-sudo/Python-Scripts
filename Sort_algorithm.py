from pathlib import Path
import shutil
import time

home = Path.home()
downloads = home / "Downloads"
Files = home / "Files"

skupiny = {
    home / "Pictures": {".jpg", ".jpeg", ".png"},
    home / "Documents": {".xlsx", ".xls", ".doc", ".odt", ".ppt", ".pptx", ".docx", ".txt"},
    home / "Archives": {".tar", ".gz", ".xz", ".zst", ".bz2", ".lz4", ".zip", ".7z",
                        ".rar", ".tgz", ".txz", ".tzst", ".tbz2", ".jar"},
    home / "P-Language": {".py", ".js", ".cpp", ".java", ".asm", ".html", ".css", ".scss"},
}


def free_path(path):
    new_path = path
    i = 1
    while new_path.exists():
        new_path = path.with_name(f"{path.stem}{i}{path.suffix}")
        i += 1
    return new_path


print("NOVA VERZE bezi", flush=True)

while True:
    for item in list(downloads.iterdir()):
        ext = item.suffix.lower()
        if ext in {".part", ".crdownload"}:
            continue

        cil = Files
        if item.is_file():
            for slozka, pripony in skupiny.items():
                if ext in pripony:
                    cil = slozka

        try:
            cil.mkdir(parents=True, exist_ok=True)
            novy = free_path(cil / item.name)
            shutil.move(item, novy)
            print(f"{item} -> {novy}", flush=True)
        except OSError as e:
            print(f"Chyba u {item}: {e}", flush=True)

    time.sleep(15)
