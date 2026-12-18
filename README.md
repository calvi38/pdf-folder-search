# PDF Folder Search

Search a local directory of text-based PDFs for documents that contain all of your search terms. This command-line utility grew out of a script I used to find a document in an archived collection.

## Run it

Use Python 3.10 or later. From the project folder, install the dependency and run the search against a directory of your own PDFs.

```shell
python -m pip install -r requirements.txt
python pdf_search.py ./documents "field notes" observations --max-pages 8
```

The search walks subdirectories and scans the first five pages of each PDF by default. Terms are matched as case-insensitive substrings and may occur on different pages of the same document. Search phrases containing spaces should be quoted.

The JSON result lists paths relative to the directory you supplied and one-based page numbers where any term was found. PDFs that could not be opened or require a password appear in the `failed` list. Extracted document text stays in memory. Image-only scans require OCR before searching.

```json
{
  "matches": [
    {"path": "archive/notes.pdf", "pages": [1, 3]}
  ],
  "failed": []
}
```
