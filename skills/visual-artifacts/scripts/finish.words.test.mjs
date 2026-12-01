// node --test scripts/finish.words.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, writeFileSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const finish = fileURLToPath(new URL('./finish.mjs', import.meta.url));
const words = (n) => Array.from({ length: n }, (_, i) => `word${i}`).join(' ');
const page = (sections) => `<!doctype html><html><head><title>t</title></head><body><main class="wrap">
<header><h1>Sign-up in one picture</h1><p class="lede">${words(20)}</p></header>
${sections}
</main></body></html>`;
const run = (html) => {
  const dir = mkdtempSync(join(tmpdir(), 'finish-words-test-'));
  const file = join(dir, 'p.html');
  writeFileSync(file, html);
  try { return { code: 0, out: execFileSync('node', [finish, file], { encoding: 'utf8', stdio: 'pipe' }), html: readFileSync(file, 'utf8') }; }
  catch (e) { return { code: e.status, out: String(e.stderr), html: readFileSync(file, 'utf8') }; }
  finally { rmSync(dir, { recursive: true, force: true }); }
};

// A diagram's labels are the picture, so 400 words inside an <svg> count as none
const PASS = page(`<section id="flow"><h2>The flow</h2><figure><svg viewBox="0 0 10 10"><text>${words(400)}</text></svg><figcaption>${words(10)}</figcaption></figure><p>${words(130)}</p></section>
<section id="next"><h2>What is next</h2><p>${words(40)}</p></section>`);
const FAIL = page(`<section id="flow"><h2>The flow</h2><p>${words(148)}</p></section>
<section id="why"><h2>Why it broke</h2><table><tr><td>${words(160)}</td></tr></table></section>`);

test('an empty file is refused, not passed', () => {
  const r = run('');
  assert.equal(r.code, 2);
  assert.match(r.out, /REFUSE the file is empty/);
  assert.equal(r.html, '');
});

test('a page within budget finishes and prints each section count', () => {
  const r = run(PASS);
  assert.equal(r.code, 0);
  assert.match(r.out, /^words: top of page 24, The flow 142, What is next 43\n/);
  assert.match(r.html, /artifact\.css:start/);
});

test('a section over 150 visible words fails, names it, and leaves the file alone', () => {
  const r = run(FAIL);
  assert.equal(r.code, 1);
  assert.match(r.out, /over 150 visible words a section/);
  assert.match(r.out, /\n {2}Why it broke: 163\n/);
  assert.doesNotMatch(r.out, / {2}The flow:/);
  assert.equal(r.html, FAIL);
});
