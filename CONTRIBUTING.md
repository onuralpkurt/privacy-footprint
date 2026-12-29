# Contributing

Contributions should keep privacy-footprint small, personal-use focused, privacy-first, and safe by default. Use Python 3 standard library where practical. Do not add scanning/probing to the LAN tool or network access, telemetry, raw-value output, or uploads to the export analyzer. Add synthetic-only tests; never commit real account exports, identifiers, device inventories, or baseline files. Run `python3 -m unittest discover -s tests -v` from the project root before proposing changes.
