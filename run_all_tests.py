"""Run each self-contained lab's unittest suite in its own working directory."""
import pathlib
import subprocess
import sys

def run_all():
    root = pathlib.Path(__file__).resolve().parent / "labs"
    suites = [p for p in sorted(root.iterdir()) if p.is_dir() and any(p.glob("test_*.py"))]
    if not suites:
        print("No lab test suites found")
        return 1
    failed = []
    for suite in suites:
        print(f"\n=== {suite.name} ===", flush=True)
        result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-v"], cwd=suite)
        if result.returncode:
            failed.append(suite.name)
    print(f"\nSuites examined: {len(suites)}; failures: {len(failed)}")
    if failed:
        print("Failed:", ", ".join(failed))
    return bool(failed)

if __name__ == "__main__":
    sys.exit(run_all())
