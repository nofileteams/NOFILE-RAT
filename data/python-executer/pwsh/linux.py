from pathlib import Path
import shutil
import sys
import platform

def get_downloads_dir():
    system = platform.system()

    # Windows → Public Downloads
    if system == "Windows":
        return Path(r"C:\Users\Public\Downloads")

    # macOS / Linux / WSL → ~/Downloads
    downloads = Path.home() / "Downloads"

    # WSL の場合は Downloads が無いことが多いので作成
    if "microsoft" in platform.release().lower():
        if not downloads.exists():
            downloads.mkdir(parents=True, exist_ok=True)

    return downloads


def main():
    script_path = Path(__file__).resolve()
    script_dir = script_path.parent
    src = script_dir / "main.py"

    if not src.exists():
        sys.exit(1)

    downloads_dir = get_downloads_dir()

    # WSL の場合は mkdir 後に exists() が False のままになるケースがあるため再チェック
    if not downloads_dir.exists():
        try:
            downloads_dir.mkdir(parents=True, exist_ok=True)
        except:
            sys.exit(1)

    # ここまで来たら確実にコピーできる
    dst = downloads_dir / "main.py"
    shutil.copy2(src, dst)


if __name__ == "__main__":
    main()