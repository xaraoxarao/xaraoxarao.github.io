// Cifra uma página ou um arquivo com a senha do cliente (mesma derivação de antes, AES-GCM).
// Uso: node encrypt.mjs page  <senha-env> <salt> <html-in>  <template-in> <out>
//      node encrypt.mjs file  <senha-env> <salt> <file-in> <out>
// A senha vem de uma variável de ambiente (nome passado no argumento) para não aparecer em logs.
import fs from 'fs';
const { subtle } = globalThis.crypto;
const enc = new TextEncoder();
const tohex = b => Buffer.from(b).toString('hex');
async function pbkdf2(pw, salt, it, hash) {
  const k = await subtle.importKey('raw', enc.encode(pw), 'PBKDF2', false, ['deriveBits']);
  return tohex(await subtle.deriveBits({ name: 'PBKDF2', hash, iterations: it, salt: enc.encode(salt) }, k, 256));
}
async function hashPassword(pw, salt) {
  let h = await pbkdf2(pw, salt, 1000, 'SHA-1');
  h = await pbkdf2(h, salt, 14000, 'SHA-256');
  return pbkdf2(h, salt, 585000, 'SHA-256');
}
async function seal(hashed, bytes) {
  const key = await subtle.importKey('raw', Buffer.from(hashed, 'hex'), 'AES-GCM', false, ['encrypt']);
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = new Uint8Array(await subtle.encrypt({ name: 'AES-GCM', iv }, key, bytes));
  return Buffer.concat([Buffer.from(iv), Buffer.from(ct)]);
}
const [, , mode, pwEnv, salt, input, ...rest] = process.argv;
const pw = process.env[pwEnv];
if (!pw) { console.error('senha ausente'); process.exit(2); }
const hashed = await hashPassword(pw, salt);
if (mode === 'page') {
  const [tpl, out] = rest;
  const payload = (await seal(hashed, fs.readFileSync(input))).toString('base64');
  const cfg = `<script>window.__XGATE={"salt":${JSON.stringify(salt)},"days":30,"payload":"${payload}"};</script>`;
  const t = fs.readFileSync(tpl, 'utf8');
  if (!t.includes('<!--XGATE-->')) throw new Error('template sem marcador');
  fs.writeFileSync(out, t.replace('<!--XGATE-->', () => cfg));
} else {
  const [out] = rest;
  fs.writeFileSync(out, await seal(hashed, fs.readFileSync(input)));
}
console.log('ok', mode);
