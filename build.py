#!/usr/bin/env python3
"""Build both self-contained AMS manuscripts using an existing TeX installation."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent


def build_one(name, engine, env, prefix):
    source = ROOT / 'papers' / (name + '.tex')
    out = ROOT / 'build' / name
    out.mkdir(parents=True, exist_ok=True)
    command = [
        engine, '-no-shell-escape', '-no-mktex=fmt', '-no-mktex=tfm',
        '-no-mktex=pk', '-interaction=nonstopmode', '-halt-on-error',
        '-file-line-error', '-jobname=' + name,
        '-output-directory=' + str(out),
        prefix + r'\input{' + str(source) + '}',
    ]
    report = {
        'name': name,
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'passes': [],
        'success': False,
    }
    for pass_number in (1, 2):
        run = subprocess.run(command, cwd=source.parent, env=env, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (out / ('pass_' + str(pass_number) + '.log')).write_text(run.stdout)
        report['passes'].append({'pass': pass_number, 'exit_code': run.returncode})
        if run.returncode:
            report['error_tail'] = run.stdout[-2400:]
            return report
    log = (out / (name + '.log')).read_text()
    report['undefined_references'] = bool(re.search(
        r'undefined references|Reference .* undefined|Citation .* undefined', log))
    report['overfull_boxes'] = re.findall(r'Overfull[^\n]*', log)
    report['rerun_requested'] = 'Rerun to get cross-references right' in log
    pdf = out / (name + '.pdf')
    report['pdf_sha256'] = hashlib.sha256(pdf.read_bytes()).hexdigest()
    match = re.search(r'Output written on .*?\((\d+) pages', log, re.S)
    report['pages'] = int(match.group(1)) if match else None
    report['success'] = not (report['undefined_references'] or report['rerun_requested'])
    if report['success']:
        (source.parent / (name + '.pdf')).write_bytes(pdf.read_bytes())
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local-format-dir', type=Path)
    parser.add_argument('--paper', choices=['old_method', 'l2_method', 'all'], default='all')
    args = parser.parse_args()
    env = os.environ.copy()
    prefix = ''
    if args.local_format_dir:
        env.update({
            'TEXFORMATS': str(args.local_format_dir.resolve()) + ':',
            'TEXINPUTS': '.:/usr/share/texlive/texmf-dist/tex//:',
            'TFMFONTS': '/usr/share/texlive/texmf-dist/fonts/tfm//:',
            'T1FONTS': '/usr/share/texlive/texmf-dist/fonts/type1//:',
            'TEXFONTMAPS': '/usr/share/texlive/texmf-dist/fonts/map//:',
            'ENCFONTS': '/usr/share/texlive/texmf-dist/fonts/enc//:',
        })
        prefix = r'\pdfmapfile{+cm.map}\pdfmapfile{+cmextra.map}\pdfmapfile{+symbols.map}'
    engine = shutil.which('pdflatex')
    if engine is None:
        raise SystemExit('pdflatex is not installed. No installation attempted.')
    names = ['old_method', 'l2_method'] if args.paper == 'all' else [args.paper]
    reports = [build_one(name, engine, env, prefix) for name in names]
    record = {
        'revision': 'I', 'date': '2026-12-09', 'manuscripts': reports,
        'success': all(r['success'] for r in reports),
        'lean_main_theorem_verified': False,
        'scope': 'LaTeX compilation and reference resolution only.',
    }
    verification = ROOT / 'verification'
    verification.mkdir(exist_ok=True)
    (verification / 'latex_build.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record, indent=2))
    return 0 if record['success'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
