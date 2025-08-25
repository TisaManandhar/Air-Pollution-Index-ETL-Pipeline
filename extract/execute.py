import sys, shutil
from pathlib import Path

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract/execute.py <path-to-raw-file> <output-folder>")
        sys.exit(1)

    raw_file = Path(sys.argv[1]).expanduser().resolve()
    output_dir = Path(sys.argv[2]).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    if not raw_file.exists():
        print(f"❌ File not found: {raw_file}")
        sys.exit(1)

    dest = output_dir / raw_file.name
    shutil.copy2(raw_file, dest)
    print(f"✅ Extract: copied {raw_file} -> {dest}")
