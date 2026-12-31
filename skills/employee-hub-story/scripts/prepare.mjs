// Build one self-contained review. The only inputs are local text and the
// packaged editor. The browser never needs access to the original workspace.
import {randomBytes} from 'node:crypto';
import {lstatSync, readFileSync, writeFileSync} from 'node:fs';

const [source, output, platform, caption, ...extra] = process.argv.slice(2);
if (!source || !output?.endsWith('.html') || !['linkedin', 'x'].includes(platform) || extra.length) {
  throw Error('Expected visual.txt review.html linkedin|x [post.txt]');
}

function reviewedText(path) {
  const stat = lstatSync(path);
  if (!stat.isFile() || stat.size > 65536) throw Error('Provide a regular UTF-8 text file up to 64 KiB.');
  const text = new TextDecoder('utf-8', {fatal: true}).decode(readFileSync(path)).trim();
  if (!text || text.length > 12000 || text.includes('\0')) {
    throw Error('Provide 1–12000 characters of reviewed text per file.');
  }
  return text;
}

const text = reviewedText(source);
const post = caption === undefined ? undefined : reviewedText(caption);
const payload = JSON.stringify({text, platform, post})
  .replaceAll('<', '\\u003c').replaceAll('>', '\\u003e').replaceAll('&', '\\u0026');

function asset(name) {
  return readFileSync(new URL('../assets/' + name, import.meta.url), 'utf8');
}

const nonce = randomBytes(18).toString('base64');
const shell = asset('review.html').replace('{{NONCE}}', nonce);
const parts = shell.split('<!-- REVIEW -->');
if (parts.length !== 2) throw Error('Invalid review template.');
const scripts = ['gifenc.js', 'exports.js', 'plan.js', 'art.js', 'editor.js'].map(name => {
  const code = asset(name);
  if (/<\/script/i.test(code)) throw Error('Unexpected script boundary in ' + name);
  return '<script nonce="' + nonce + '">\n' + code + '</script>';
});
const input = '<script nonce="' + nonce + '" type="application/json" id="input">' + payload + '</script>';
const html = [parts[0], input, ...scripts, parts[1]].join('\n');
writeFileSync(output, html, {mode: 0o600, flag: 'wx'});
