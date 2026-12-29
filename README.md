# privacy-footprint

An offline, standard-library analyzer for a JSON or CSV account-data export that you choose. It reports broad privacy-relevant field categories and possible email, phone, and handle patterns. Reports contain category counts and field paths only—**never source values**—and the tool does not upload, transmit, or log input data. It scans a selected file, not the whole computer.

## Use

Python 3.10+. Install locally with `python3 -m pip install -e .`.

```sh
python3 -m unittest discover -s tests -v
python3 -m privacy_footprint fixtures/sample-export.json
python3 -m privacy_footprint fixtures/sample-export.json --json report.json
python3 -m privacy_footprint your-export.csv --output report.txt
```

The fixture uses fictional/example values and is safe for tests. Inspect reports before sharing: field names/paths and category counts can still disclose context. Input files are read locally and never modified. The program writes only the report you request (stdout by default); use a trusted local folder.

## Limits and privacy

Heuristics can miss or misclassify data, especially international phone numbers, obfuscated identifiers, nested/irregular exports, and non-English field names. A match indicates a pattern or sensitive-looking field, not confirmed exposure or public visibility. No report is proof that an export contains no sensitive data. The tool does not contact account providers, validate identifiers, or assess account security. Do not use it with data you are not authorized to inspect. Keep original exports private and delete temporary copies/reports when no longer needed.
