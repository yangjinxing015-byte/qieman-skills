#!/usr/bin/env python3
"""Skill entry point: python scripts/run.py --config config.json [--demo]"""
from __future__ import annotations
import argparse
import os
import sys
from pathlib import Path
from common import load_env, read_json, write_json
from figma_agent import discover_figma
from frontend_agent import explore_frontend
from matcher import match_frames
from report import write_outputs

ROOT = Path(__file__).resolve().parent.parent


def configure_paths(config, config_file):
    base = Path(config_file).resolve().parent
    config = {**config}
    output = Path(config.get('output_dir', 'output/default'))
    config['output_dir'] = str((base / output).resolve()) if not output.is_absolute() else str(output)
    frontend = {**config.get('frontend', {})}
    for field in ('repo_path', 'storage_state'):
        value = frontend.get(field)
        if value:
            p = Path(value)
            frontend[field] = str((base / p).resolve()) if not p.is_absolute() else str(p)
    config['frontend'] = frontend
    return config


def main(argv=None):
    parser = argparse.ArgumentParser(description='Automated Figma Frame ↔ existing frontend state mapper')
    parser.add_argument('--config', default='config.json')
    parser.add_argument('--demo', action='store_true', help='Local mock data; no external API/browser needed')
    parser.add_argument('--step', choices=('all', 'figma', 'frontend', 'match'), default='all')
    args = parser.parse_args(argv)
    config_file = Path(args.config).resolve()
    load_env(ROOT / '.env')
    load_env(config_file.parent / '.env')
    cfg = configure_paths(read_json(config_file), config_file)
    out = Path(cfg['output_dir'])
    out.mkdir(parents=True, exist_ok=True)
    if args.demo:
        mock = ROOT / 'examples' / 'fixtures'
        figma = read_json(mock / 'figma-frames.json')
        frontend = read_json(mock / 'frontend-inventory.json')
        # Fixture asset paths are relative to their bundle, so the demo survives ZIP extraction.
        for item in figma.get('frames', []):
            if item.get('screenshot_path'):
                item['screenshot_path'] = str((mock / Path(item['screenshot_path']).name).resolve())
        for item in frontend.get('states', []):
            if item.get('screenshot_path'):
                item['screenshot_path'] = str((mock / Path(item['screenshot_path']).name).resolve())
        print('DEMO mode: using local fixtures; no test environment or Figma accessed')
    else:
        figma_file, frontend_file = out / 'figma-frames.json', out / 'frontend-inventory.json'
        if args.step in ('all', 'figma'):
            print('[B] Fetching Figma frames...')
            figma = discover_figma(cfg.get('figma_urls', []), cfg.get('figma', {}), out, os.getenv('FIGMA_TOKEN'))
            write_json(figma_file, figma)
            print(f'  frames: {figma["count"]}, errors: {len(figma["errors"])}')
        else:
            figma = read_json(figma_file)
        if args.step in ('all', 'frontend'):
            print('[A] Crawling existing frontend + safe UI states...')
            frontend = explore_frontend(cfg.get('frontend', {}), out)
            write_json(frontend_file, frontend)
            print(f'  states: {frontend["count"]}, errors: {len(frontend["errors"])}')
        else:
            frontend = read_json(frontend_file)
    print('[C] Matching candidate frames to captured frontend states...')
    mapping = match_frames(figma, frontend, cfg.get('matching', {}))
    summary = write_outputs(out, figma, frontend, mapping)
    print(f'[Done] {out / "report.html"}')
    for key, value in summary.items():
        if key not in ('figma_errors', 'note'):
            print(f'  {key}: {value}')
    if not args.demo and (figma.get('errors') or frontend.get('errors')):
        print('[Notice] There were partial collection errors; inspect output inventories and summary.')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        print(f'[FAIL] {exc}', file=sys.stderr)
        sys.exit(1)
