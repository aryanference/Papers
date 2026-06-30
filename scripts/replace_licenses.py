#!/usr/bin/env python3
"""Replace aryan/aryan tokens with 'aryan' across the repo.

Creates a .bak backup for each modified file.
"""
import re
from pathlib import Path

ROOT = Path('.').resolve()
PAT = re.compile(r"\b(aryan|aryan|©|aryan|aryan|aryan|aryan|aryan|aryan)\b", re.IGNORECASE)
EXTS = {'.py', '.md', '.txt', '.ipynb'}

def replace_in_file(path: Path) -> bool:
    try:
        text = path.read_text(encoding='utf-8', errors='ignore')
    except Exception:
        return False
    new = PAT.sub('aryan', text)
    if new != text:
        bak = path.with_suffix(path.suffix + '.bak')
        try:
            # Save explicit backup
            bak.write_text(text, encoding='utf-8')
        except Exception:
            pass
        try:
            path.write_text(new, encoding='utf-8')
            print(f'Updated: {path}')
            return True
        except Exception as e:
            print(f'Failed to write {path}: {e}')
    return False

def main():
    changed = 0
    for p in ROOT.rglob('*'):
        if p.is_file() and p.suffix in EXTS:
            try:
                if replace_in_file(p):
                    changed += 1
            except Exception as e:
                print(f'Error processing {p}: {e}')
    print(f'Done. Files changed: {changed}')

if __name__ == '__main__':
    main()
