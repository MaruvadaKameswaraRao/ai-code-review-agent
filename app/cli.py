import argparse
from pathlib import Path
from app.reviewer import CodeReviewAgent

def main():
    parser = argparse.ArgumentParser(description="Run code review against a git diff file")
    parser.add_argument("--diff", required=True, help="Path to diff file")
    args = parser.parse_args()

    diff = Path(args.diff).read_text()
    result = CodeReviewAgent().review(diff)
    print(result.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
