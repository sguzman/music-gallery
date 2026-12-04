# Music Gallery / Guitar Tabs split

Source snapshot: [aeb619d](https://github.com/sguzman/music-gallery/tree/aeb619d149ea248e749f35264afb61a35d9454ce).

- Guitar Tabs has all 32 canonical guitar practice records (636 note events), verified against the source excluding only fullVersion; the Kirby guitar candidate and practice-specific checks were also transferred.
- Music Gallery now has 28 available arrangements and 4 pending provenance records. Canonical guitar-specific fields have been removed from the current branch, while fullVersion objects and existing full artifacts remain unchanged.
- MIDI rendering, source tempo maps, transport, mixing and export are retained; guitar tabs and practice-only UI removed.
- Pending records retain publication restrictions; no new source ingestion is authorized.
- Read-back verification passed for all 32 fullVersion records (exact structural equality), and all 47 original full-score, MIDI and MusicXML blobs (identical SHA). Guitar Tabs deployment passed: https://github.com/sguzman/guitar-tabs/actions/runs/47266478584.
- Stale generated hybrid pages/catalog removed from source control; CI generates the MIDI-only versions. Browser QA remains pending.
