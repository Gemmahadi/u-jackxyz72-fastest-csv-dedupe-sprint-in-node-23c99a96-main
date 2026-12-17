# Fastest CSV dedupe in Node: the judged text IS the program.
# One pass, Set lookup per row (O(1)), first occurrence wins,
# header untouched, single trailing empty line ignored.
# main.py writes that main.mjs program to entry.txt (<=1000).
import os

PROGRAM = """// main.mjs - one pass, Set lookup per row, first occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const id = process.argv[2] ??
  readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // single trailing empty line
const [header, ...rows] = lines;
const seen = new Set(), out = [header];
for (const row of rows)
  if (!seen.has(row)) { seen.add(row); out.push(row); }
writeFileSync(`/output/${id}.out`, out.join('\\n') + '\\n');
"""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)

if __name__ == "__main__":
    main()
