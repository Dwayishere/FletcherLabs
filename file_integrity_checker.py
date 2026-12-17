
import hashlib
import argparse
from pathlib import Path


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description="SHA-256 File Integrity Checker"
    )

    parser.add_argument("file", help="Path to the file to check")
    args = parser.parse_args()

    path = Path(args.file)

    if not path.is_file():
        print("Error: File not found.")
        return

    print(f"File: {path.name}")
    print(f"SHA-256: {calculate_hash(path)}")


if __name__ == "__main__":
    main()
