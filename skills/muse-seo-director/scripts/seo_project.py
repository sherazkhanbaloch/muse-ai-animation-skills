#!/usr/bin/env python3
"""Local SEO project records. Does not crawl, submit, publish, or measure rankings."""
import argparse
import json
import math
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

STATUSES = {'proposed', 'ready', 'in_progress', 'blocked', 'implemented', 'verified', 'dismissed'}
KINDS = {'observation', 'reported', 'inference', 'hypothesis', 'recommendation'}


def fail_constant(value):
    raise ValueError('Non-finite JSON number: ' + value)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON field: ' + key)
        result[key] = value
    return result


def decode(text):
    return json.loads(text, parse_constant=fail_constant, object_pairs_hook=unique_pairs)


def read_json(path):
    return decode(path.read_text(encoding='utf-8-sig'))


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    return isinstance(value, list) and all(nonempty(x) for x in value)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def valid_url(value):
    if not nonempty(value) or any(c.isspace() for c in value):
        return False
    try:
        p = urlsplit(value)
        return p.scheme in {'http', 'https'} and bool(p.hostname) and not p.username and not p.password
    except ValueError:
        return False


def valid_time(value):
    if not isinstance(value, str):
        return False
    try:
        t = datetime.fromisoformat(value.replace('Z', '+00:00'))
        return t.tzinfo is not None
    except ValueError:
        return False


def scope_ok(value):
    return nonempty(value) or (strings(value) and bool(value))


def validate(project, evidence, issues):
    errors, warnings = [], []
    if not isinstance(project, dict):
        return ['seo-project.json must be an object'], warnings
    if project.get('schema_version') != '1.0':
        errors.append('Unsupported project schema_version; expected 1.0')
    for key in ['project_id', 'site_url']:
        if not nonempty(project.get(key)):
            errors.append('project.' + key + ' must be a nonempty string')
    if not valid_url(project.get('site_url')):
        errors.append('project.site_url must be an absolute HTTP(S) URL without credentials')
    for key in ['target_markets', 'goals', 'constraints', 'approved_actions', 'workstreams', 'decisions']:
        if not isinstance(project.get(key), list):
            errors.append('project.' + key + ' must be an array')
    for market in project.get('target_markets', []) if isinstance(project.get('target_markets'), list) else []:
        if not isinstance(market, dict) or not all(nonempty(market.get(k)) for k in ['country', 'language']):
            errors.append('Each target market needs country and language strings')
    access = project.get('access')
    if not isinstance(access, dict) or not all(strings(access.get(k)) for k in ['available', 'missing', 'read_only']):
        errors.append('project.access needs available, missing and read_only string arrays')
    for key in ['baseline_period', 'comparison_period']:
        period = project.get(key)
        if key not in project:
            errors.append('project.' + key + ' is missing (use null if unknown)')
        elif period is not None:
            try:
                if not isinstance(period, dict) or not nonempty(period.get('timezone')):
                    raise ValueError()
                start, end = date.fromisoformat(period['start']), date.fromisoformat(period['end'])
                if start > end:
                    raise ValueError()
            except (ValueError, TypeError, KeyError):
                errors.append('project.' + key + ' requires start <= end ISO dates and timezone')
    if not isinstance(evidence, list) or not isinstance(issues, list):
        return errors + ['Evidence and issues must be arrays'], warnings
    evidence_map = {}
    for n, ev in enumerate(evidence):
        at = 'evidence[' + str(n) + ']'
        if not isinstance(ev, dict):
            errors.append(at + ' must be an object')
            continue
        for key in ['evidence_id', 'source', 'claim']:
            if not nonempty(ev.get(key)):
                errors.append(at + '.' + key + ' must be nonempty')
        eid = ev.get('evidence_id')
        if nonempty(eid):
            if eid in evidence_map:
                errors.append('Duplicate evidence_id: ' + eid)
            evidence_map[eid] = ev
        if ev.get('kind') not in KINDS:
            errors.append(at + '.kind is invalid')
        if not valid_time(ev.get('captured_at')):
            errors.append(at + '.captured_at requires ISO datetime with timezone')
        if not scope_ok(ev.get('scope')):
            errors.append(at + '.scope must be nonempty text or an array of strings')
    issue_map = {}
    for n, issue in enumerate(issues):
        at = 'issues[' + str(n) + ']'
        if not isinstance(issue, dict):
            errors.append(at + ' must be an object')
            continue
        for key in ['issue_id', 'workstream', 'title', 'recommended_action', 'acceptance_test', 'rollback']:
            if not nonempty(issue.get(key)):
                errors.append(at + '.' + key + ' must be nonempty')
        iid = issue.get('issue_id')
        if nonempty(iid):
            if iid in issue_map:
                errors.append('Duplicate issue_id: ' + iid)
            issue_map[iid] = issue
        if 'owner' not in issue or (issue['owner'] is not None and not isinstance(issue['owner'], str)):
            errors.append(at + '.owner must be text or null')
        if not scope_ok(issue.get('scope')):
            errors.append(at + '.scope is invalid')
        impact, confidence, effort = (issue.get(k) for k in ['impact', 'confidence', 'effort'])
        if not isinstance(impact, int) or isinstance(impact, bool) or not 1 <= impact <= 5:
            errors.append(at + '.impact must be an integer 1-5')
        if not number(confidence) or not 0 <= confidence <= 1:
            errors.append(at + '.confidence must be finite and between 0 and 1')
        if not number(effort) or effort <= 0:
            errors.append(at + '.effort must be finite and > 0')
        if isinstance(impact, int) and not isinstance(impact, bool) and 1 <= impact <= 5 and number(confidence) and 0 <= confidence <= 1 and number(effort) and effort > 0:
            if not math.isfinite(impact * confidence / effort):
                errors.append(at + '.priority calculation exceeds numeric limits; rescale effort')
        if issue.get('risk') not in {'low', 'medium', 'high'}:
            errors.append(at + '.risk is invalid')
        if issue.get('status') not in STATUSES:
            errors.append(at + '.status is invalid')
        for key in ['evidence_ids', 'dependencies', 'verification_evidence_ids']:
            if key == 'verification_evidence_ids' and key not in issue:
                continue
            refs = issue.get(key)
            if not strings(refs) or len(refs) != len(set(refs)):
                errors.append(at + '.' + key + ' needs distinct nonempty strings')
                continue
            if key != 'dependencies':
                for ref in refs:
                    if ref not in evidence_map:
                        errors.append(at + '.' + key + ' references missing evidence: ' + ref)
        if issue.get('status') in {'ready', 'in_progress', 'implemented', 'verified'} and not issue.get('evidence_ids'):
            errors.append(at + ' needs evidence before execution')
        if issue.get('status') == 'verified':
            refs = issue.get('verification_evidence_ids', [])
            if not refs:
                errors.append(at + ' needs verification_evidence_ids')
            if strings(refs):
                for ref in refs:
                    if ref in evidence_map and evidence_map[ref].get('kind') not in {'observation', 'reported'}:
                        errors.append(at + ' verification must cite observed or reported results')
        if not issue.get('evidence_ids'):
            warnings.append(at + ' is an unsubstantiated proposal; gather evidence')
    for iid, issue in issue_map.items():
        deps = issue.get('dependencies', [])
        if not strings(deps):
            continue
        for dep in deps:
            if dep not in issue_map:
                errors.append(iid + ' has unknown dependency ' + dep)
            elif issue.get('status') in {'implemented', 'verified'} and issue_map[dep].get('status') not in {'implemented', 'verified'}:
                warnings.append(iid + ' has an unfinished dependency: ' + dep)
    visiting, visited = set(), set()
    def visit(iid):
        if iid in visiting:
            errors.append('Dependency cycle includes ' + iid)
            return
        if iid in visited:
            return
        visiting.add(iid)
        deps = issue_map[iid].get('dependencies', [])
        for dep in deps if strings(deps) else []:
            if dep in issue_map:
                visit(dep)
        visiting.remove(iid)
        visited.add(iid)
    for iid in issue_map:
        visit(iid)
    return errors, warnings


def load_project(folder):
    project = read_json(folder / 'seo-project.json')
    evidence = [decode(line) for line in (folder / 'evidence.jsonl').read_text(encoding='utf-8-sig').splitlines() if line.strip()]
    return project, evidence, read_json(folder / 'issues.json')


def init_project(folder, site, project_id):
    if not valid_url(site) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', project_id):
        raise ValueError('Use a valid HTTP(S) site and a simple project ID')
    assets = Path(__file__).resolve().parents[1] / 'assets'
    names = ['seo-project.json', 'evidence.jsonl', 'issues.json', 'decisions.md']
    if any((folder / name).exists() for name in names):
        raise ValueError('Project files already exist; initialization never overwrites them')
    folder.mkdir(parents=True, exist_ok=True)
    project = read_json(assets / 'seo-project.json')
    project.update(project_id=project_id, site_url=site)
    contents = {'seo-project.json': json.dumps(project, indent=2) + '\n', 'issues.json': '[]\n', 'evidence.jsonl': '', 'decisions.md': '# Decisions\n\nRecord date, decision, evidence, alternatives, owner, and affected scope.\n'}
    for name, content in contents.items():
        with (folder / name).open('x', encoding='utf-8') as handle:
            handle.write(content)
    return {'initialized': str(folder), 'files': names}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ['init', 'validate', 'prioritize', 'report']:
        cmd = sub.add_parser(name)
        cmd.add_argument('project', type=Path)
        if name == 'init':
            cmd.add_argument('--site', required=True)
            cmd.add_argument('--project-id', required=True)
    args = parser.parse_args()
    try:
        if args.command == 'init':
            print(json.dumps(init_project(args.project, args.site, args.project_id), indent=2))
            return 0
        project, evidence, issues = load_project(args.project)
        errors, warnings = validate(project, evidence, issues)
        if args.command == 'validate' or errors:
            print(json.dumps({'valid': not errors, 'errors': errors, 'warnings': warnings, 'evidence_records': len(evidence), 'issues': len(issues)}, indent=2))
            return 1 if errors else 0
        ranked = sorted(issues, key=lambda x: (-x['impact'] * x['confidence'] / x['effort'], x['issue_id']))
        rows = [{'issue_id': x['issue_id'], 'title': x['title'], 'priority': round(x['impact'] * x['confidence'] / x['effort'], 4), 'status': x['status'], 'risk': x['risk'], 'dependencies': x['dependencies']} for x in ranked]
        if args.command == 'prioritize':
            print(json.dumps({'heuristic': 'impact * confidence / effort; review incident severity and dependencies first', 'issues': rows, 'warnings': warnings}, indent=2))
        else:
            counts = {state: sum(i['status'] == state for i in issues) for state in sorted(STATUSES)}
            print(json.dumps({'project_id': project['project_id'], 'site_url': project['site_url'], 'evidence_records': len(evidence), 'status_counts': counts, 'backlog': rows, 'warnings': warnings, 'limitations': 'Record validation only; no live crawl, causal analysis, or evidence authenticity check.'}, indent=2))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
