"""Render the six Inbound vs Outbound variations to ../variations as 1080x1350 JPGs.

Usage: python3 render.py [v1 v2 ...] [--out DIR]
Needs Pillow, Node and Playwright with Chromium. See README.md.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
SIZE = (1080, 1350)
NAMES = {
    'v1': 'v1_dark_intent-spectrum',
    'v2': 'v2_soft_bento',
    'v3': 'v3_dark_pull-vs-push',
    'v4': 'v4_soft_logo-wall',
    'v5': 'v5_dark_gtm-table',
    'v6': 'v6_soft_editorial',
}


def main():
    ap = argparse.ArgumentParser(description='Render the post variations.')
    ap.add_argument('names', nargs='*', metavar='vN', help='variations to render (default: all six)')
    ap.add_argument('--out', type=Path, default=HERE.parent / 'variations', help='output folder')
    args = ap.parse_args()
    names = args.names or list(NAMES)
    unknown = [n for n in names if n not in NAMES]
    if unknown:
        ap.error(f"unknown variation: {', '.join(unknown)} (choose from {', '.join(NAMES)})")

    env = dict(os.environ)
    if 'NODE_PATH' not in env:  # lets Node find a globally installed Playwright
        env['NODE_PATH'] = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True, check=True).stdout.strip()

    with tempfile.TemporaryDirectory() as tmp:
        build = Path(tmp)
        shutil.copytree(HERE / 'assets', build / 'assets')
        subprocess.run([sys.executable, str(HERE / 'post6.py'), str(build)], check=True)
        log = subprocess.run(['node', str(HERE / 'shot.js'), str(build), str(build), *names],
                             env=env, check=True, stdout=subprocess.PIPE, text=True).stdout
        print(log, end='')
        over = [n for n, bottom, foot in re.findall(r'(v\d) content bottom (\d+) footer top (\d+)', log)
                if int(bottom) > int(foot)]
        if over:
            sys.exit(f"Content runs into the footer in {', '.join(over)}. No images were written.")
        args.out.mkdir(parents=True, exist_ok=True)
        for n in names:
            dest = args.out / f'{NAMES[n]}.jpg'
            with Image.open(build / f'{n}@2x.png') as im:
                im.convert('RGB').resize(SIZE, Image.LANCZOS).save(dest, quality=95)
            print('wrote', dest)


if __name__ == '__main__':
    main()
