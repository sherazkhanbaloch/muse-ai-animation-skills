#!/usr/bin/env python3
"""Summarize comparable search exports; never infer missing rows or causal effects."""
import argparse
import csv
import json
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

ALIASES = {'top_pages': 'page', 'pages': 'page', 'top_queries': 'query',
           'queries': 'query', 'dates': 'date', 'average_position': 'position',
           'avg._position': 'position', 'avg_position': 'position'}
SCOPE_FIELDS = ('provider', 'property', 'report', 'search_type', 'aggregation',
                'timezone', 'filters', 'coverage')


def header(value):
    key = value.strip().lower().replace(' ', '_')
    return ALIASES.get(key, key)


def columns(value):
    result = [header(x) for x in value.split(',') if x.strip()]
    if len(result) != len(set(result)):
        raise ValueError('Duplicate dimension in column list')
    return result


def number(value, field, row, optional=False):
    raw = value.strip()
    if raw in ('', '-', '~', 'N/A', 'n/a', 'null'):
        if optional:
            return None
        raise ValueError(f'Row {row}: {field} is unknown, not zero')
    # A thousands separator must not be mistaken for a decimal separator.
    if ',' in raw:
        parts = raw.split('.')
        integer = parts[0]
        groups = integer.split(',')
        if len(parts) > 2 or not (groups[0].isdigit() and 1 <= len(groups[0]) <= 3
                                 and all(g.isdigit() and len(g) == 3 for g in groups[1:])):
            raise ValueError(f'Row {row}: invalid numeric format for {field}')
        raw = raw.replace(',', '')
    try:
        value = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError(f'Row {row}: invalid {field}') from exc
    if not value.is_finite() or value < 0:
        raise ValueError(f'Row {row}: {field} must be finite and nonnegative')
    if field in ('clicks', 'impressions') and value != value.to_integral_value():
        raise ValueError(f'Row {row}: {field} must be a whole count')
    return value


def read_context(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('Context must be an object')
    for field in SCOPE_FIELDS:
        if field not in data:
            raise ValueError(f'Context missing {field}')
    for field in ('provider', 'property', 'report', 'search_type', 'aggregation', 'timezone', 'coverage'):
        if not isinstance(data[field], str) or not data[field].strip():
            raise ValueError(f'Context {field} must be a nonempty string')
    if not isinstance(data['filters'], dict):
        raise ValueError('Context filters must be an object')
    if not isinstance(data.get('complete'), bool):
        raise ValueError('Context complete must be true or false')
    start, end = date.fromisoformat(data['start_date']), date.fromisoformat(data['end_date'])
    if start > end:
        raise ValueError('Context start_date is after end_date')
    data['start_date'], data['end_date'] = start.isoformat(), end.isoformat()
    data['days'] = (end - start).days + 1
    return data


def read_rows(path, keys, context):
    records, seen = [], set()
    with Path(path).open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.reader(handle)
        try:
            names = [header(x) for x in next(reader)]
        except StopIteration as exc:
            raise ValueError('CSV is empty') from exc
        if len(names) != len(set(names)) or any(not n for n in names):
            raise ValueError('CSV has duplicate or blank headers after normalization')
        required = set(keys) | {'clicks', 'impressions'}
        if not required.issubset(names):
            raise ValueError('CSV missing columns: ' + ', '.join(sorted(required - set(names))))
        for rownum, cells in enumerate(reader, 2):
            if not cells or all(not x.strip() for x in cells):
                continue
            if len(cells) != len(names):
                raise ValueError(f'Row {rownum}: wrong number of columns')
            row = dict(zip(names, cells))
            key = tuple(row[x] for x in keys)
            if any(not part.strip() for part in key):
                raise ValueError(f'Row {rownum}: missing row-grain dimension')
            if key in seen:
                raise ValueError(f'Row {rownum}: duplicate row-grain key; do not double-count exports')
            seen.add(key)
            if 'date' in row:
                d = date.fromisoformat(row['date'])
                if not date.fromisoformat(context['start_date']) <= d <= date.fromisoformat(context['end_date']):
                    raise ValueError(f'Row {rownum}: date lies outside declared context')
            clicks = number(row['clicks'], 'clicks', rownum)
            impressions = number(row['impressions'], 'impressions', rownum)
            position = number(row.get('position', ''), 'position', rownum, optional=True)
            if clicks > impressions:
                raise ValueError(f'Row {rownum}: clicks exceed impressions')
            if impressions > 0 and position is not None and position < 1:
                raise ValueError(f'Row {rownum}: positive impressions require position >= 1')
            row['_clicks'], row['_impressions'], row['_position'] = clicks, impressions, position
            records.append(row)
    if not records:
        raise ValueError('CSV contains no data rows; an empty export is not confirmed zero traffic')
    return records


def summary(rows):
    clicks = sum((x['_clicks'] for x in rows), Decimal(0))
    impressions = sum((x['_impressions'] for x in rows), Decimal(0))
    known = [x for x in rows if x['_position'] is not None and x['_impressions'] > 0]
    known_impressions = sum((x['_impressions'] for x in known), Decimal(0))
    weighted = sum((x['_position'] * x['_impressions'] for x in known), Decimal(0))
    known_mean = float(weighted / known_impressions) if known_impressions else None
    return {'rows': len(rows), 'clicks': int(clicks), 'impressions': int(impressions),
            'ctr': float(clicks / impressions) if impressions else None,
            'position': known_mean if known_impressions == impressions else None,
            'known_position_weighted_mean': known_mean,
            'position_impressions': int(known_impressions),
            'position_coverage': float(known_impressions / impressions) if impressions else None}


def grouped(rows, dimensions):
    result = {}
    for row in rows:
        key = tuple(row[x] for x in dimensions)
        result.setdefault(key, []).append(row)
    return result


def delta(current, baseline):
    result = {}
    for field in ('clicks', 'impressions', 'ctr', 'position'):
        c, b = current[field], baseline[field]
        if c is None or b is None:
            result[field] = {'absolute': None, 'relative': None}
        else:
            result[field] = {'absolute': c - b, 'relative': (c - b) / b if b else None}
    result['ctr_percentage_points'] = ((current['ctr'] - baseline['ctr']) * 100
                                      if current['ctr'] is not None and baseline['ctr'] is not None else None)
    return result


def run(args):
    keys, dimensions = columns(args.keys), columns(args.group_by)
    if {'clicks', 'impressions', 'ctr', 'position'} & set(keys):
        raise ValueError('Metric columns cannot be row-grain dimensions')
    if not keys:
        raise ValueError('Declare at least one --keys row-grain dimension')
    if not set(dimensions).issubset(keys):
        raise ValueError('--group-by dimensions must be in --keys')
    context = read_context(args.context)
    rows = read_rows(args.csv, keys, context)
    buckets = grouped(rows, dimensions)
    result = {'schema_version': '1.0', 'source_file': str(Path(args.csv)), 'context': context,
              'keys': keys, 'group_by': dimensions, 'totals': summary(rows), 'groups': [],
              'limitations': ['Metrics describe supplied rows, not guaranteed property totals.',
                              'Missing rows are unknown, never imputed as zero.',
                              'CTR is recomputed; position is impression-weighted only within the declared export scope.',
                              'The script validates declared scope but cannot verify source export completeness or causal effects.']}
    if not context['complete']:
        result['limitations'].append('The declared reporting period contains incomplete data.')
    baseline_buckets = {}
    if args.baseline:
        if not args.baseline_context:
            raise ValueError('--baseline-context is required with --baseline')
        before = read_context(args.baseline_context)
        for field in SCOPE_FIELDS:
            if context[field] != before[field]:
                raise ValueError(f'Cannot compare different {field} scopes')
        if not context['complete'] or not before['complete']:
            raise ValueError('Do not compare incomplete periods')
        if context['days'] != before['days']:
            raise ValueError('Comparison periods must have equal day counts')
        if max(context['start_date'], before['start_date']) <= min(context['end_date'], before['end_date']):
            raise ValueError('Comparison periods overlap')
        baseline_rows = read_rows(args.baseline, keys, before)
        baseline_buckets = grouped(baseline_rows, dimensions)
        result['baseline_context'] = before
        result['baseline_totals'] = summary(baseline_rows)
        result['total_delta'] = delta(result['totals'], result['baseline_totals'])
        result['limitations'].append('Equal-length periods can still differ in seasonality, query mix, and other confounders.')
    elif args.baseline_context:
        raise ValueError('--baseline-context requires --baseline')
    for key in sorted(set(buckets) | set(baseline_buckets)):
        current = summary(buckets[key]) if key in buckets else None
        previous = summary(baseline_buckets[key]) if key in baseline_buckets else None
        entry = {'dimensions': dict(zip(dimensions, key)), 'current': current}
        if args.baseline:
            entry.update(baseline=previous,
                         coverage='both' if current is not None and previous is not None else ('current_only' if current is not None else 'baseline_only'),
                         delta=delta(current, previous) if current is not None and previous is not None else None)
        result['groups'].append(entry)
    encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
    if args.output:
        mode = 'w' if args.overwrite else 'x'
        with Path(args.output).open(mode, encoding='utf-8') as handle:
            handle.write(encoded)
        print(f'Wrote {args.output}; {len(rows)} current rows')
    else:
        print(encoded, end='')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv')
    parser.add_argument('--context', required=True)
    parser.add_argument('--keys', required=True, help='All dimensions defining a unique input row, comma separated')
    parser.add_argument('--group-by', default='', help='Subset of keys; omitted produces an all-row group')
    parser.add_argument('--baseline')
    parser.add_argument('--baseline-context')
    parser.add_argument('--output')
    parser.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    try:
        run(args)
    except (ValueError, TypeError, KeyError, OSError, csv.Error) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
