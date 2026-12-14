
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

scripts = [
    PROJECT_DIR / "scripts" / "generate_data.py",
    PROJECT_DIR / "scripts" / "cleaning_pipeline.py"
]

print("=" * 50)
print("PAPER TRAIL BOOKS – DATA PIPELINE")
print("=" * 50)

for script in scripts:
    print(f"\nRunning: {script.name}")

    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=PROJECT_DIR
    )

    if result.returncode != 0:
        print(f"\nPIPELINE FAILED: {script.name}")
        sys.exit(result.returncode)

print("\n" + "=" * 50)
print("PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 50)
