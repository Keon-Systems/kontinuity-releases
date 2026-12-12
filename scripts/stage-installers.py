#!/usr/bin/env python3
"""Stage only the macOS and Linux installers from one Desktop workflow run."""
import argparse
import hashlib
import shutil
import subprocess
import tempfile
from pathlib import Path

REPO = 'Keon-Systems/keon-kontinuity'


def stage(run, dest):
    if dest.exists():
        raise SystemExit(f'Refusing to replace {dest}')
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        root = Path(tmp)
        out = root / 'release'
        out.mkdir()
        sums = []
        for runner, formats in [('macos-latest', ['dmg']),
                                ('ubuntu-22.04', ['deb', 'rpm', 'AppImage'])]:
            bundle = root / runner
            subprocess.run(['gh', 'run', 'download', run, '--repo', REPO,
                            '--name', f'kontinuity-desktop-{runner}',
                            '--dir', str(bundle)], check=True)
            for ext in formats:
                matches = list(bundle.glob(f'{ext.lower()}/*.{ext}'))
                if len(matches) != 1 or not matches[0].is_file():
                    raise SystemExit(f'Expected one {ext} installer in {runner}')
                src = matches[0]
                dst = out / src.name
                shutil.copyfile(src, dst)
                digest = hashlib.sha256()
                with dst.open('rb') as f:
                    for chunk in iter(lambda: f.read(1024 * 1024), b''):
                        digest.update(chunk)
                sums.append(f'{digest.hexdigest()}  {dst.name}\n')
        (out / 'SHA256SUMS').write_text(''.join(sorted(sums)))
        out.rename(dest)
    print(f'Installers and SHA256SUMS ready in {dest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=int, help='Desktop workflow run ID')
    parser.add_argument('destination', type=Path, help='new staging directory')
    args = parser.parse_args()
    stage(str(args.run), args.destination)
