import argparse
import json

from checker import check_groundedness


def main():
    parser = argparse.ArgumentParser(description="Check each answer sentence against a reference.")
    parser.add_argument("--reference", required=True, help="Reference text to check against.")
    parser.add_argument("--answer", required=True, help="AI-generated answer to check.")
    args = parser.parse_args()

    results = check_groundedness(args.reference, args.answer)
    print(json.dumps(results, indent=4))


if __name__ == "__main__":
    main()
