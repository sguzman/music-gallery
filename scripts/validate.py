#!/usr/bin/env python3
from pathlib import Path
from build import ROOT, SONGS, load_full
import json

def main():
    available=pending=0
    for path in sorted(SONGS.glob("*.json")):
        song=json.loads(path.read_text(encoding="utf-8"))
        assert song["slug"]==path.stem
        assert not (set(song)&{"sections","parts","arrangement","playback","stats","musical","verification"}), path
        full=load_full(song)
        if full.get("status")!="available":
            pending+=1
            continue
        available+=1
        assert full["musical"]["unitsPerQuarter"]>0
        assert full["musical"]["defaultBpm"]>0
        assert full["tracks"]
        for track in full["tracks"]:
            assert track["events"]
            assert all(e["type"]!="note" or (e["start"]>=0 and e["duration"]>0 and 0<=e["midi"]<=127) for e in track["events"]),path
    assert available>=28, "Previously available arrangements must not disappear"
    print(f"Validated {available} available and {pending} pending MIDI records.")

if __name__=="__main__":
    main()
