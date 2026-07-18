import argparse
import os
import shutil
from pathlib import Path


def copy_and_sort_files(src: Path, dst: Path):

    try:
        for item in src.iterdir():

            if item.is_dir():
                copy_and_sort_files(item, dst)

            elif item.is_file():
                ext = item.suffix.lower().strip(".") or "no_extension"
                ext_dir = dst / ext

                ext_dir.mkdir(parents=True, exist_ok=True)

                shutil.copy2(item, ext_dir)

    except PermissionError:
        print(f"Немає прав доступу: {src}")
    except FileNotFoundError:
        print(f"File or directory not found: {src}")
    except Exception as e:
        print(f"Processing error {src}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Recursive file sorter")
    parser.add_argument("src", help="The path to the source directory")
    parser.add_argument(
        "dst",
        nargs="?",
        default="dist",
        help="The path to the destination directory (default: dist)"
    )

    args = parser.parse_args()

    src_path = Path(args.src)
    dst_path = Path(args.dst)

    if not src_path.exists() or not src_path.is_dir():
        print("The path to the source directory is incorrect.")
        return

    dst_path.mkdir(parents=True, exist_ok=True)

    print(f"Start processing: {src_path}")
    print(f"Copying from: {dst_path}\n")

    copy_and_sort_files(src_path, dst_path)

    print("\n Done! Files copied and sorted successfully.")


if __name__ == "__main__":
    main()
