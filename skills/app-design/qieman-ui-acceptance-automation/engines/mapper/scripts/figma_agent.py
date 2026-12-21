"""Agent B: deterministic Figma node extraction and image export."""
from __future__ import annotations
import re
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, quote, urlencode
from common import http_get, filename


def parse_figma_url(url):
    p = urlsplit(url)
    if not p.hostname or not (p.hostname == 'figma.com' or p.hostname.endswith('.figma.com')):
        raise ValueError('Only figma.com file/design/proto URLs are supported')
    match = re.search(r'/(?:design|file|proto)/([^/?#]+)', p.path)
    if not match:
        raise ValueError('No file key in URL')
    node = parse_qs(p.query).get('node-id', [None])[0]
    return match.group(1), node.replace('-', ':') if node else None


def get_texts(node, limit=75):
    result = []
    def visit(n):
        if len(result) >= limit:
            return
        if n.get('type') == 'TEXT' and n.get('characters'):
            result.append(n['characters'][:220])
        for child in n.get('children', []):
            visit(child)
    visit(node)
    return result


SCREEN_TYPES = {'FRAME', 'INSTANCE', 'COMPONENT'}
CONTAINER_TYPES = {'DOCUMENT', 'CANVAS', 'SECTION', 'GROUP'}


def _bounds(node):
    box = node.get('absoluteBoundingBox') or {}
    return round(box.get('width') or 0), round(box.get('height') or 0)


def _find_node(data, node_id):
    found = {'node': None, 'page': ''}

    def walk(node, page):
        if found['node'] is not None:
            return
        if node.get('type') == 'CANVAS':
            page = node.get('name', '')
        if node.get('id') == node_id:
            found['node'] = node
            found['page'] = page
            return
        for child in node.get('children') or []:
            walk(child, page)

    walk(data.get('document') or {}, '')
    return found


def _screen_children(node):
    """One entry per placed screen. Do not open a screen and export its inner frames."""
    screens = []
    for child in node.get('children') or []:
        ctype = child.get('type')
        if ctype in ('SECTION', 'GROUP'):
            screens.extend(_screen_children(child))
        elif ctype in SCREEN_TYPES:
            width, height = _bounds(child)
            if width == 0 and height == 0:
                continue
            screens.append(child)
    return screens


def _nodes_for_link(target, scope):
    ntype = target.get('type')
    if ntype in CONTAINER_TYPES:
        return _screen_children(target)
    if ntype in SCREEN_TYPES:
        if scope == 'all':
            return [target] + _screen_children(target)
        return [target]
    return _screen_children(target)


def _record(data, file_key, page_name, node, parent_path):
    nid = node['id']
    width, height = _bounds(node)
    return {
        'frame_key': f'{file_key}::{nid}', 'file_key': file_key,
        'file_name': data.get('name', ''), 'file_version': data.get('version', ''),
        'page_name': page_name, 'frame_id': nid, 'frame_name': node.get('name', ''),
        'layer_path': ' / '.join(parent_path + [node.get('name', '')]),
        'figma_url': f'https://www.figma.com/design/{quote(file_key)}/?{urlencode({"node-id": nid.replace(":", "-")})}',
        'width': width, 'height': height,
        'texts': get_texts(node), 'screenshot_path': None,
        'error': None,
    }


def collect_frames(data, file_key, source_url, cfg):
    frames = []
    include_pages = cfg.get('include_pages') or []
    scope = cfg.get('frame_scope', 'top-level')
    max_frames = int(cfg.get('max_frames', 200))
    explicit_node = parse_figma_url(source_url)[1]

    if explicit_node:
        found = _find_node(data, explicit_node)
        target = found['node']
        if target is None:
            return []
        page_name = found['page']
        if include_pages and page_name and page_name not in include_pages:
            return []
        for node in _nodes_for_link(target, scope)[:max_frames]:
            frames.append(_record(data, file_key, page_name, node, [page_name] if page_name else []))
        return frames

    def walk(node, page_name, parent_path, has_frame):
        if len(frames) >= max_frames:
            return
        ntype = node.get('type')
        if ntype == 'CANVAS':
            page_name = node.get('name', '')
            if include_pages and page_name not in include_pages:
                return
        is_screen = ntype in SCREEN_TYPES
        if is_screen and (scope == 'all' or not has_frame):
            width, height = _bounds(node)
            if not (width == 0 and height == 0):
                frames.append(_record(data, file_key, page_name, node, parent_path))
        for child in node.get('children') or []:
            walk(child, page_name, parent_path + ([node.get('name', '')] if ntype not in ('DOCUMENT', 'CANVAS') else []), has_frame or is_screen)

    for page in (data.get('document') or {}).get('children') or []:
        walk(page, '', [], False)
    return frames


def discover_figma(figma_urls, settings, out_dir, token):
    if not token:
        raise RuntimeError('FIGMA_TOKEN not set. Add it to .env or your environment.')
    from urllib.parse import urlencode
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    images = out_dir / 'screenshots' / 'figma'
    images.mkdir(parents=True, exist_ok=True)
    groups = {}
    for url in figma_urls:
        key, node = parse_figma_url(url)
        groups.setdefault(key, []).append((url, node))
    frames, errors = [], []
    for key, sources in groups.items():
        try:
            data = http_get(f'https://api.figma.com/v1/files/{quote(key)}', token=token)
            if data.get('err'):
                raise RuntimeError(str(data['err']))
            # A node-id keeps that subtree. A canvas/section exports each placed screen,
            # including instances. It does not switch the whole file to frame_scope=all.
            if any(n is None for _, n in sources):
                file_frames = collect_frames(data, key, next(u for u,n in sources if n is None), settings)
            else:
                file_frames = []
                for url, _ in sources:
                    file_frames += collect_frames(data, key, url, settings)
            seen = set()
            file_frames = [f for f in file_frames if not (f['frame_key'] in seen or seen.add(f['frame_key']))]
            if settings.get('download_images', True) and file_frames:
                for index in range(0, len(file_frames), 25):
                    batch = file_frames[index:index+25]
                    params = urlencode({'ids': ','.join(x['frame_id'] for x in batch), 'format': 'png', 'scale': settings.get('image_scale', 1)})
                    try:
                        result = http_get(f'https://api.figma.com/v1/images/{quote(key)}?{params}', token=token)
                        for f in batch:
                            link = (result.get('images') or {}).get(f['frame_id'])
                            if not link:
                                f['error'] = 'Figma render image unavailable'
                                continue
                            try:
                                blob = http_get(link, binary=True)
                                path = images / f'{filename(key)}_{filename(f["frame_id"])}.png'
                                path.write_bytes(blob)
                                f['screenshot_path'] = str(path.resolve())
                            except Exception as e:
                                f['error'] = f'Image download: {e}'
                    except Exception as e:
                        for f in batch:
                            f['error'] = f'Image API: {e}'
            frames.extend(file_frames)
        except Exception as exc:
            errors.append({'file_key': key, 'error': str(exc)})
    return {'frames': frames, 'errors': errors, 'count': len(frames)}
