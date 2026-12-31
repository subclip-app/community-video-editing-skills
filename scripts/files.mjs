import { readdir, lstat, realpath } from 'node:fs/promises';
import { resolve, relative, sep } from 'node:path';
// Files the OS writes by itself (Finder, Explorer). They are git-ignored, so listing one in files.json made the
// installer fail with a 404 for the whole skill.
const OS_JUNK = /^(\.DS_Store|Thumbs\.db|desktop\.ini|\._.*)$/u;
export async function walk(root) {
  const files = [];
  for (const entry of (await readdir(root, { withFileTypes: true })).sort((a, b) => a.name.localeCompare(b.name, 'en'))) {
    if (OS_JUNK.test(entry.name)) continue;
    const path = resolve(root, entry.name);
    if (entry.isSymbolicLink()) throw Error(`Symlinks are not allowed: ${path}`);
    if (entry.isDirectory()) files.push(...await walk(path));
    else if (entry.isFile()) files.push(path);
    else throw Error(`Unsupported file: ${path}`);
  }
  return files;
}
export async function localFile(root, path) {
  if (typeof path !== 'string' || !path || path.includes('\\') || path.startsWith('/') || path.split('/').some(p => p === '..' || p === '.')) throw Error(`Invalid relative path: ${path}`);
  const canonicalRoot = await realpath(root);
  const full = resolve(canonicalRoot, path); const actual = await realpath(full);
  if (relative(canonicalRoot, actual).startsWith(`..${sep}`) || actual !== full || !(await lstat(full)).isFile()) throw Error(`Expected a regular local file: ${path}`);
  return full;
}
