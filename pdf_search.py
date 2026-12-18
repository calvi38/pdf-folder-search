import argparse
import json
from pathlib import Path

import pymupdf


def search(root, terms, max_pages):
    matches = []
    failed = []
    for path in sorted(root.rglob("*")):
        if path.suffix.casefold() != ".pdf" or not path.is_file():
            continue
        relative_path = path.relative_to(root).as_posix()
        remaining = set(terms)
        matched_pages = []
        try:
            with pymupdf.open(path) as document:
                if document.needs_pass:
                    failed.append(relative_path)
                    continue
                for page_index in range(min(max_pages, len(document))):
                    page_text = document[page_index].get_text().casefold()
                    page_terms = {term for term in terms if term in page_text}
                    if page_terms:
                        matched_pages.append(page_index + 1)
                        remaining.difference_update(page_terms)
        except (OSError, RuntimeError, ValueError):
            failed.append(relative_path)
            continue
        if not remaining:
            matches.append({"path": relative_path, "pages": matched_pages})
    return {"matches": matches, "failed": failed}


def main():
    parser = argparse.ArgumentParser(
        description="Find PDFs containing all requested text terms."
    )
    parser.add_argument("directory", type=Path)
    parser.add_argument("terms", nargs="+", help="Case-insensitive text to find")
    parser.add_argument("--max-pages", type=int, default=5)
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error("directory must be an existing directory")
    if args.max_pages < 1:
        parser.error("--max-pages must be at least 1")
    terms = {term.strip().casefold() for term in args.terms}
    if "" in terms:
        parser.error("search terms must contain text")
    print(json.dumps(search(args.directory, terms, args.max_pages), indent=2))


if __name__ == "__main__":
    main()
