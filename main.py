from pathlib import Path
import subprocess
import sys


def main() -> None:
  app_path = Path(__file__).resolve().parent / "src" / "app.py"
  subprocess.run(
      [sys.executable, "-m", "streamlit", "run", str(app_path), *sys.argv[1:]],
      check=True,
  )


if __name__ == "__main__":
  main()