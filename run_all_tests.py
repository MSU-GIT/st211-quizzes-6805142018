from pathlib import Path
import os
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
SUITES = [
    ".",
    "Roman to Numerical",
    "quiz-01",
    "quiz-02",
    "quiz-03",
    "quiz-04",
    "quiz-05",
    "quiz-06",
    "quiz-07",
    "lab-mock-objects",
]


def main():
    failures = []
    for suite in SUITES:
        print(f"\n{'=' * 18} {suite} {'=' * 18}", flush=True)
        folder = ROOT if suite == "." else ROOT / suite
        env = os.environ.copy()
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env["PYTHONPATH"] = str(folder)
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
            cwd=folder,
            env=env,
        )
        if result.returncode:
            failures.append((suite, result.returncode))

    if failures:
        print("\nFAILED SUITES:")
        for suite, code in failures:
            print(f" - {suite}: exit code {code}")
        return 1

    print("\nAll test suites completed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
