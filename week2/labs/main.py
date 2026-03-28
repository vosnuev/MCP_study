from pathlib import Path


def main():
    project_root = Path(__file__).resolve().parent
    notebooks = sorted(path.name for path in (project_root / "notebooks").glob("*.ipynb"))

    print("Week 2 labs are ready.")
    print()
    print("Recommended commands:")
    print("  uv sync --project week2/labs")
    print("  uv run --project week2/labs jupyter lab")
    print()
    print("Available notebooks:")
    for name in notebooks:
        print(f"  - {name}")


if __name__ == "__main__":
    main()
