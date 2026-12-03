// news-image-20261203 — entrypoint (Node 22, standard library only).
//
// The image itself is entry.png beside this file: a one-page front page
// summing up the world news of Thursday 3 December 2026, drawn by render.py
// (Pillow + DejaVu, all news text embedded in that script, no network, no
// clock, no randomness). This program only copies it to the output folder
// the grader reads, so two runs produce byte-identical output.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { chmodSync, copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const here = new URL(".", import.meta.url).pathname;
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

copyFileSync(source, target);
chmodSync(target, 0o644);

// Self-check against the gate's limits, reported on stderr without failing:
// the gate itself decides, but a local run should show a problem first.
const bytes = statSync(target).size;
const head = readFileSync(target).subarray(0, 32);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const width = isPng ? head.readUInt32BE(16) : -1;
const height = isPng ? head.readUInt32BE(20) : -1;
if (!isPng) console.error("main.ts: entry.png is not a PNG");
if (bytes > MAX_BYTES)
  console.error(`main.ts: entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
if (width > MAX_SIDE || height > MAX_SIDE)
  console.error(`main.ts: entry.png is ${width}x${height} (max ${MAX_SIDE}x${MAX_SIDE})`);
console.log(`main.ts: wrote ${target} (${bytes} bytes, ${width}x${height})`);
