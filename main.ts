// Entry program, make.fun bounty "Nine seconds before the deadline".
//
// The post is the entry: everything the house scores is read from it on X. This
// program therefore only copies the post's address out, POST.json at the repo
// root -> <output>/POST.json, in the same bytes.
//
// Directories: the repository is $MAKEFUN_BOT_DIR when set, else the folder this
// file lives in; the output is $MAKEFUN_OUTPUT_DIR when set, else /output. Only
// that one file is written, so both grader runs produce identical bytes.
//
// Deterministic: no network, no wall clock, no files outside the repo.

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const NAME = 'POST.json';
const byteLevel = 'utf8';

function repoRoot(): string {
  const env = process.env.MAKEFUN_BOT_DIR;
  if (env) return resolve(env);
  return dirname(fileURLToPath(import.meta.url));
}

const from = join(repoRoot(), NAME);
const to = join(resolve(process.env.MAKEFUN_OUTPUT_DIR ?? '/output'), NAME);

let bytes: Buffer;
try {
  bytes = readFileSync(from);
} catch (cause) {
  console.error(`cannot read ${from}: ${(cause as Error).message}`);
  process.exit(1);
}

// validate that it is JSON and holds an X post url
try {
  const parsed = JSON.parse(bytes.toString('utf8'));
  if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
    throw new Error('POST.json must be a JSON object');
  }
  const url = (parsed as { url?: unknown }).url;
  if (typeof url !== 'string' || !/^https?:\/\/(?:www\.|mobile\.)?(?:x|twitter)\.com\/(?:i\/web\/status\/|[A-Za-z0-9_]{1,30}\/status\/)\d{1,25}/.test(url)) {
    throw new Error('POST.json url is not an X post address');
  }
} catch (err) {
  console.error(`POST.json invalid: ${(err as Error).message}`);
  process.exit(1);
}

mkdirSync(dirname(to), { recursive: true });
writeFileSync(to, bytes);
console.log(`${NAME} (${bytes.length} bytes) -> ${to}`);
void byteLevel;
