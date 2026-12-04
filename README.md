# Music Gallery

A static, searchable library of source-backed MIDI arrangements, complete multitrack scores, synchronized playback, live track mixing, source tempo maps and MIDI export.

[Open Music Gallery](https://sguzman.github.io/music-gallery/).

The guitar practice library was separated into [Guitar Tabs](https://github.com/sguzman/guitar-tabs). All 32 guitar arrangements were transferred before removing the practice data here. This repository now stores complete arrangements and pending source/provenance records only. Incomplete arrangements are not listed in the listening library, and publication-rights gates are unchanged.

## Build and validate

Run `python3 scripts/validate.py`, `node scripts/test-full-version.mjs`, `node scripts/test-full-interaction.mjs`, and `python3 scripts/build.py`. Serve the repository root with a static HTTP server. GitHub Actions deploys the generated catalog and song pages.

## Data model

`data/songs/*.json` contains song identity, origin, taxonomy, source provenance, and `fullVersion` metadata. Full arrangements are inline or reference existing normalized artifacts under `data/ingested`. The original licensed source files, import tools, queue governance and rights restrictions are retained. The build produces `data/catalog.json` and shareable `songs/<slug>/index.html` pages without modifying canonical records.

See [split record](MIGRATION.md) for the migration and verification status.
