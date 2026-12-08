#!/usr/bin/env python3
"""Validate a local programmatic SEO pilot catalog or produce escaped noindex previews."""
import argparse
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

SLUG = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,78}[a-z0-9])?\Z')


def unique_pairs(pairs):
    out = {}
    for key, val in pairs:
        if key in out:
            raise ValueError('Duplicate JSON key: ' + key)
        out[key] = val
    return out


def reject_constant(value):
    raise ValueError('Non-finite JSON number: ' + value)


def read_catalog(path):
    return json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_pairs, parse_constant=reject_constant)


def text_ok(value):
    return isinstance(value, str) and bool(value.strip())


def has_value(value):
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return True


def http_url(value, origin=False):
    if not text_ok(value) or any(c.isspace() or ord(c) < 32 for c in value):
        return False
    try:
        p = urlsplit(value)
        if p.scheme not in {'http', 'https'} or not p.hostname or p.username or p.password:
            return False
        _ = p.port
        if origin and (p.path not in {'', '/'} or p.query or p.fragment):
            return False
        return True
    except ValueError:
        return False


def parse_date(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        raise ValueError('Expected YYYY-MM-DD date')
    return date.fromisoformat(value)


def normalized(value):
    return ' '.join(value.casefold().split())


def validate(catalog, as_of):
    errors, blockers, warnings = [], [], []
    if not isinstance(catalog, dict):
        return {'valid': False, 'errors': ['Catalog must be an object'], 'release_blockers': [], 'warnings': [], 'record_count': 0, 'ready_for_editorial_release': False}
    if catalog.get('schema_version') != '1.0':
        errors.append('schema_version must be 1.0')
    if not http_url(catalog.get('site_origin'), origin=True):
        errors.append('site_origin must be an HTTP(S) origin without credentials, path, query or fragment')
    prefix = catalog.get('url_prefix')
    if not isinstance(prefix, str) or not prefix.startswith('/') or (prefix != '/' and not all(SLUG.fullmatch(x) for x in prefix.strip('/').split('/'))) or (isinstance(prefix, str) and '//' in prefix):
        errors.append('url_prefix must be / or an absolute path of lowercase ASCII slug segments')
    max_age = catalog.get('max_age_days')
    if not isinstance(max_age, int) or isinstance(max_age, bool) or max_age < 0:
        errors.append('max_age_days must be a nonnegative integer')
    required = catalog.get('required_fields')
    if not isinstance(required, list) or not all(text_ok(x) for x in required) or (isinstance(required, list) and all(isinstance(x, str) for x in required) and len(required) != len(set(required))):
        errors.append('required_fields must contain distinct nonempty field names')
        required = []
    provenance = catalog.get('provenance')
    if not isinstance(provenance, dict):
        errors.append('provenance must be an object')
    else:
        for key in ['name', 'source_ref', 'reuse_basis', 'owner', 'refresh_method']:
            if not text_ok(provenance.get(key)):
                blockers.append('provenance.' + key + ' is incomplete')
        if text_ok(provenance.get('source_ref')) and not http_url(provenance['source_ref']):
            errors.append('provenance.source_ref must be an HTTP(S) URL')
    template = catalog.get('template')
    if not isinstance(template, dict) or not text_ok(template.get('version')) or not isinstance(template.get('reviewed'), bool):
        errors.append('template requires a version string and reviewed boolean')
    elif not template['reviewed'] or not text_ok(template.get('review_evidence')):
        blockers.append('Template review evidence is incomplete')
    records = catalog.get('records')
    if not isinstance(records, list) or not records:
        errors.append('records must be a nonempty array')
        records = []
    ids, slugs, content, titles = {}, {}, {}, {}
    for n, row in enumerate(records):
        at = 'records[' + str(n) + ']'
        if not isinstance(row, dict):
            errors.append(at + ' must be an object')
            continue
        for field in ['id', 'slug', 'title', 'summary', 'unique_value']:
            if not text_ok(row.get(field)):
                errors.append(at + '.' + field + ' must be a nonempty string')
        iid = row.get('id')
        if text_ok(iid):
            key = iid.strip()
            if key in ids:
                errors.append(at + ' duplicates id in record ' + str(ids[key]))
            ids[key] = n
        slug = row.get('slug')
        if not isinstance(slug, str) or not SLUG.fullmatch(slug):
            errors.append(at + '.slug must be a lowercase ASCII slug up to 80 characters')
        elif slug in slugs:
            errors.append(at + ' has a URL collision with record ' + str(slugs[slug]))
        else:
            slugs[slug] = n
        facts = row.get('facts')
        if not isinstance(facts, dict):
            errors.append(at + '.facts must be an object')
        else:
            for field in required:
                if not has_value(facts.get(field)):
                    blockers.append(at + ' is missing required fact ' + field)
        refs = row.get('source_refs')
        if not isinstance(refs, list) or not refs or not all(http_url(x) for x in refs):
            errors.append(at + '.source_refs requires at least one HTTP(S) source URL')
        updated = None
        try:
            updated = parse_date(row.get('updated_at'))
            if updated > as_of:
                errors.append(at + '.updated_at is in the future relative to --as-of')
            elif isinstance(max_age, int) and not isinstance(max_age, bool) and max_age >= 0 and (as_of - updated).days > max_age:
                blockers.append(at + ' exceeds the catalog freshness policy')
        except (ValueError, TypeError):
            errors.append(at + '.updated_at must be a valid YYYY-MM-DD date')
        if text_ok(row.get('summary')) and text_ok(row.get('unique_value')):
            key = (normalized(row['summary']), normalized(row['unique_value']))
            if key in content:
                blockers.append(at + ' repeats summary and unique_value of record ' + str(content[key]))
            content[key] = n
        if text_ok(row.get('title')):
            key = normalized(row['title'])
            if key in titles:
                warnings.append(at + ' shares a title with record ' + str(titles[key]) + '; review intent and differentiation')
            titles[key] = n
        review = row.get('review')
        if not isinstance(review, dict) or review.get('status') not in {'draft', 'approved', 'rejected'}:
            errors.append(at + '.review needs status draft, approved or rejected')
        elif review['status'] != 'approved':
            blockers.append(at + ' has not received recorded editorial approval')
        else:
            for field in ['reviewer', 'evidence_ref']:
                if not text_ok(review.get(field)):
                    blockers.append(at + '.review.' + field + ' is incomplete')
            try:
                reviewed = parse_date(review.get('reviewed_at'))
                if reviewed > as_of:
                    errors.append(at + '.review.reviewed_at is in the future')
                elif updated is not None and reviewed < updated:
                    blockers.append(at + ' changed after its recorded review')
            except (ValueError, TypeError):
                blockers.append(at + '.review.reviewed_at is missing or invalid')
    return {'valid': not errors, 'errors': errors, 'release_blockers': blockers, 'warnings': warnings, 'record_count': len(records), 'ready_for_editorial_release': not errors and not blockers, 'as_of': as_of.isoformat(), 'limitations': 'Checks local declarations only; does not verify sources, genuine utility, authority to publish, indexability or outcomes.'}


def esc(value):
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    return html.escape(value, quote=True)


def page(title, body, canonical=None):
    canonical_tag = '<link rel="canonical" href="' + esc(canonical) + '">' if canonical else ''
    return '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">' + canonical_tag + '<title>' + esc(title) + '</title></head><body><p><strong>LOCAL PREVIEW — NOT PUBLISHED OR APPROVED</strong></p>' + body + '</body></html>\n'


def preview(catalog, out, limit):
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError('Preview destination must be new or empty; existing files are never overwritten')
    out.mkdir(parents=True, exist_ok=True)
    links = []
    selected = catalog['records'][:limit]
    for n, row in enumerate(selected, 1):
        filename = f'preview-{n:04d}.html'
        origin = catalog['site_origin'].rstrip('/')
        prefix = catalog['url_prefix'].strip('/')
        canonical = origin + '/' + (prefix + '/' if prefix else '') + row['slug']
        facts = ''.join('<tr><th scope="row">' + esc(k) + '</th><td>' + esc(v) + '</td></tr>' for k, v in row['facts'].items())
        refs = ''.join('<li><a href="' + esc(ref) + '">' + esc(ref) + '</a></li>' for ref in row['source_refs'])
        body = '<h1>' + esc(row['title']) + '</h1><p>' + esc(row['summary']) + '</p><h2>Intended utility</h2><p>' + esc(row['unique_value']) + '</p><table><caption>Supplied facts; verify before any release</caption><tbody>' + facts + '</tbody></table><h2>Source references</h2><ul>' + refs + '</ul><p>Data date: ' + esc(row['updated_at']) + '</p><p>Review status: ' + esc(row['review']['status']) + '</p><p><a href="index.html">Preview index</a></p>'
        with (out / filename).open('x', encoding='utf-8') as handle:
            handle.write(page(row['title'], body, canonical))
        links.append('<li><a href="' + filename + '">' + esc(row['title']) + '</a></li>')
    with (out / 'index.html').open('x', encoding='utf-8') as handle:
        handle.write(page('Programmatic SEO pilot preview', '<h1>Pilot preview</h1><p>These files are local previews. Noindex is not access control.</p><ul>' + ''.join(links) + '</ul>'))
    return {'preview_directory': str(out), 'rendered_records': len(selected), 'total_records': len(catalog['records']), 'published': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ['validate', 'preview']:
        cmd = sub.add_parser(name)
        cmd.add_argument('catalog', type=Path)
        cmd.add_argument('--as-of', required=True, type=parse_date)
        if name == 'validate':
            cmd.add_argument('--ready', action='store_true', help='Fail if recorded release prerequisites are incomplete')
        else:
            cmd.add_argument('--out', type=Path, required=True)
            cmd.add_argument('--limit', type=int, default=5)
    args = parser.parse_args()
    try:
        catalog = read_catalog(args.catalog)
        result = validate(catalog, args.as_of)
        if args.command == 'validate':
            print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
            return 1 if not result['valid'] or (args.ready and not result['ready_for_editorial_release']) else 0
        if not result['valid']:
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return 1
        if not 1 <= args.limit <= 50:
            raise ValueError('--limit must be between 1 and 50')
        output = preview(catalog, args.out, args.limit)
        output['release_blockers'] = result['release_blockers']
        print(json.dumps(output, indent=2, ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
