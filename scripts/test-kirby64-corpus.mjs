#!/usr/bin/env node
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";

const queue=JSON.parse(readFileSync(new URL("../data/intake/kirby64-corpus.json",import.meta.url),"utf8"));
assert.equal(queue.governance.status,"locked-by-user");
assert.deepEqual(queue.queue.map(x=>x.order),[1,2,3,4,5,6,7,8,9,10]);
assert.deepEqual(queue.queue.map(x=>x.title),[
  "0² / Zero-Two","Factory Inspection","Miracle Matter","Ripple Star","Pop Star",
  "Aqua Star","Boss","Shiver Star","Neo Star","Dark Star / Heading for 0²"
]);
assert.equal(queue.queue[0].status,"incomplete-full-rendition-blocked");
assert.ok(queue.queue.slice(1).every(x=>x.status==="frozen-pending-full-rendition-viability"));

const a=JSON.parse(readFileSync(new URL("../data/ingested/kirby64-zero-two.midi-analysis.json",import.meta.url),"utf8"));
assert.equal(a.midi.format,1);
assert.equal(a.midi.trackCount,14);
assert.equal(a.midi.ticksPerQuarter,96);
assert.equal(a.midi.tempoMap[0].bpm,170.000085);
assert.equal(a.tracks[5].noteCount,205);
assert.deepEqual([a.tracks[5].minMidi,a.tracks[5].maxMidi],[59,101]);

console.log("Kirby 64 full-rendition queue and MIDI profile: PASS");
