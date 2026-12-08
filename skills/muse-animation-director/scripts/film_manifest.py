#!/usr/bin/env python3
"""Initialize and inspect portable Muse film manifests; never certify media quality."""

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path, PurePosixPath

STAGES = ('brief', 'screenplay', 'visuals', 'storyboard', 'animatic',
          'animation', 'audio', 'edit', 'qa', 'delivery')
STAGE_STATES = {'pending', 'in_progress', 'reviewed', 'locked', 'blocked', 'not_applicable'}
MEDIA_STATES = {'planned', 'prepared', 'generated', 'reviewed', 'needs_revision', 'locked'}
OUTPUT_STATES = {'planned', 'rendered', 'reviewed', 'delivered'}
REAL_MEDIA = {'generated', 'reviewed', 'locked'}
DIRECTORIES = ('story', 'visuals', 'boards', 'shots', 'audio', 'edit', 'exports', 'production')
LIMITATION = ('Checks cover manifest structure, declared metadata, and file existence only; '
              'they do not probe, decode, hear, or visually inspect media or certify a finished film.')


def rational(value):
    return f'{value.numerator}/{value.denominator}'


def in_states(value, allowed):
    return isinstance(value, str) and value in allowed


def load_json(path):
    def reject_constant(value):
        raise ValueError(f'Non-finite JSON number: {value}')
    with Path(path).open(encoding='utf-8') as stream:
        return json.load(stream, parse_constant=reject_constant)


class Validator:
    def __init__(self, data, base, timing=False, delivery=False):
        self.data, self.base = data, base.resolve()
        self.timing, self.delivery = timing or delivery, delivery
        self.errors, self.warnings, self.ids, self.rows = [], [], set(), []
        self.fps, self.total = None, 0

    def issue(self, path, message, warning=False):
        (self.warnings if warning else self.errors).append({'path': path, 'message': message})

    def obj(self, value, path):
        if not isinstance(value, dict):
            self.issue(path, 'Expected an object.')
            return {}
        return value

    def array(self, value, path):
        if not isinstance(value, list):
            self.issue(path, 'Expected an array.')
            return []
        return value

    def integer(self, value, path, minimum=0):
        if type(value) is not int or value < minimum:
            self.issue(path, f'Expected an integer >= {minimum}; booleans are not integers.')
            return None
        return value

    def text(self, value, path):
        if not isinstance(value, str) or not value.strip():
            self.issue(path, 'Expected a nonempty string.')
            return None
        return value

    def rate(self, value, path):
        value = self.obj(value, path)
        num = self.integer(value.get('num'), path + '.num', 1)
        den = self.integer(value.get('den'), path + '.den', 1)
        return Fraction(num, den) if num is not None and den is not None else None

    def identifier(self, value, path):
        value = self.text(value, path)
        if value is not None:
            if value in self.ids:
                self.issue(path, 'Duplicate ID: ' + value)
            self.ids.add(value)
        return value

    def state(self, value, path, allowed=MEDIA_STATES):
        if not isinstance(value, str) or value not in allowed:
            self.issue(path, 'Expected one of: ' + ', '.join(sorted(allowed)))

    def file(self, value, path, required=False):
        if value is None:
            if required:
                self.issue(path, 'An actual nonempty project file is required.')
            return
        if not isinstance(value, str) or not value.strip():
            self.issue(path, 'Expected a project-relative POSIX file path or null.')
            return
        pure = PurePosixPath(value)
        if (pure.is_absolute() or '..' in pure.parts or '\\' in value or ':' in value
                or any(ord(c) < 32 for c in value) or pure.as_posix() == '.'):
            self.issue(path, 'Unsafe path: absolute paths, traversal, backslashes, URLs, and control characters are forbidden.')
            return
        try:
            resolved = (self.base / value).resolve()
            resolved.relative_to(self.base)
        except (ValueError, OSError, RuntimeError):
            self.issue(path, 'Path escapes the project or cannot be safely resolved (including symlinks).')
            return
        try:
            if required and (not resolved.is_file() or resolved.stat().st_size == 0):
                self.issue(path, 'Declared output is missing, empty, or not a regular file.')
            elif resolved.exists() and not resolved.is_file():
                self.issue(path, 'Artifact path points to a directory or other non-file.')
        except OSError as exc:
            self.issue(path, 'Cannot inspect artifact: ' + str(exc))

    def id_array(self, value, path):
        values = self.array(value, path)
        seen, result = set(), []
        for i, item in enumerate(values):
            item = self.text(item, f'{path}[{i}]')
            if item is not None:
                if item in seen:
                    self.issue(f'{path}[{i}]', 'Duplicate reference: ' + item)
                seen.add(item)
                result.append(item)
        return result

    def take(self, value, path, shot_id):
        value = self.obj(value, path)
        identity = self.identifier(value.get('id'), path + '.id')
        if identity and shot_id and not re.fullmatch(re.escape(shot_id) + r'_T\d{2,}', identity):
            self.issue(path + '.id', 'Take ID must extend its shot ID with _T and at least two digits.')
        self.file(value.get('path'), path + '.path', True)
        count = self.integer(value.get('frame_count'), path + '.frame_count', 1)
        start = self.integer(value.get('source_in_frame'), path + '.source_in_frame')
        if count is not None and start is not None and start >= count:
            self.issue(path + '.source_in_frame', 'Source start must be before the source end.')
        if 'fps' in value:
            rate = self.rate(value['fps'], path + '.fps')
            if rate and self.fps and rate != self.fps:
                self.issue(path + '.fps', 'Take must be conformed to the project frame rate.')
        if 'status' in value:
            self.state(value['status'], path + '.status', MEDIA_STATES | {'rejected'})
        return value

    def shot_checks(self, shots, asset_ids):
        durations, overlaps = [], []
        for i, raw in enumerate(shots):
            path = f'shots[{i}]'
            shot = self.obj(raw, path)
            sid = self.identifier(shot.get('id'), path + '.id')
            seq = self.text(shot.get('sequence_id'), path + '.sequence_id')
            scene = self.text(shot.get('scene_id'), path + '.scene_id')
            if seq and not re.fullmatch(r'SQ\d{3,}', seq):
                self.issue(path + '.sequence_id', 'Expected SQ followed by at least three digits.')
            if seq and scene and not re.fullmatch(re.escape(seq) + r'_SC\d{3,}', scene):
                self.issue(path + '.scene_id', 'Scene ID must extend its sequence ID with _SC and at least three digits.')
            if sid and scene and not re.fullmatch(re.escape(scene) + r'_SH\d{3,}', sid):
                self.issue(path + '.id', 'Shot ID must extend its scene ID with _SH and at least three digits.')
            duration = self.integer(shot.get('duration_frames'), path + '.duration_frames', 1)
            overlap = self.integer(shot.get('transition_in_frames'), path + '.transition_in_frames')
            durations.append(duration)
            overlaps.append(overlap)
            self.state(shot.get('status'), path + '.status')
            self.id_array(shot.get('character_ids'), path + '.character_ids')
            if 'prop_ids' in shot:
                self.id_array(shot['prop_ids'], path + '.prop_ids')
            refs = self.id_array(shot.get('reference_asset_ids'), path + '.reference_asset_ids')
            for ref in refs:
                if ref not in asset_ids:
                    self.issue(path + '.reference_asset_ids', 'Unknown asset reference: ' + ref)
            handles = self.obj(shot.get('handles_frames', {'head': 0, 'tail': 0}), path + '.handles_frames')
            head = self.integer(handles.get('head'), path + '.handles_frames.head')
            tail = self.integer(handles.get('tail'), path + '.handles_frames.tail')
            takes = [self.take(t, f'{path}.takes[{j}]', sid)
                     for j, t in enumerate(self.array(shot.get('takes'), path + '.takes'))]
            if 'selected_take' not in shot:
                self.issue(path + '.selected_take', 'Required field; use null before selecting an actual take.')
            selected = shot.get('selected_take')
            if selected is not None:
                selected = self.obj(selected, path + '.selected_take')
                matches = [t for t in takes if isinstance(selected.get('id'), str) and t.get('id') == selected['id']]
                if len(matches) != 1 or matches[0] != selected:
                    self.issue(path + '.selected_take', 'Selected take must exactly match one record in takes.')
                start, count = selected.get('source_in_frame'), selected.get('frame_count')
                if all(type(x) is int for x in (start, count, duration, head, tail)):
                    if start < head or start + duration + tail > count:
                        self.issue(path + '.selected_take', 'Selected source range does not cover duration plus requested head/tail handles.')
                self.file(selected.get('path'), path + '.selected_take.path', True)
            elif shot.get('status') == 'locked':
                self.issue(path + '.selected_take', 'A locked shot requires a selected actual take.')
            elif in_states(shot.get('status'), {'generated', 'reviewed'}) and not takes:
                self.issue(path + '.takes', 'Generated/reviewed shots require actual takes, even before one is selected.')
            if self.delivery and (shot.get('status') != 'locked' or selected is None):
                self.issue(path + '.status', 'Delivery requires a locked shot with a selected actual take.')
            if duration is not None and overlap is not None:
                start = self.total - overlap
                self.total = start + duration
                self.rows.append({'shot_id': sid, 'sequence_id': seq, 'scene_id': scene,
                                  'start_frame': start, 'end_frame': self.total,
                                  'duration_frames': duration, 'transition_in_frames': overlap,
                                  'status': shot.get('status'),
                                  'selected_take_id': selected.get('id') if selected else '',
                                  'path': selected.get('path') if selected else ''})
        for i, (duration, overlap) in enumerate(zip(durations, overlaps)):
            if overlap is None or duration is None:
                continue
            if i == 0 and overlap != 0:
                self.issue('shots[0].transition_in_frames', 'The first shot must have zero incoming overlap.')
            if overlap >= duration or (i and durations[i - 1] is not None and overlap >= durations[i - 1]):
                self.issue(f'shots[{i}].transition_in_frames', 'Overlap must be shorter than both adjacent shots.')
            if i + 1 < len(shots) and overlaps[i + 1] is not None and overlap + overlaps[i + 1] > duration:
                self.issue(f'shots[{i}]', 'Incoming and outgoing overlaps exceed the shot duration; use a separate multilayer edit description.')

    def run(self):
        data = self.obj(self.data, '$')
        if data.get('schema_version') != '1.0':
            self.issue('schema_version', 'Expected "1.0".')
        project = self.obj(data.get('project'), 'project')
        for key in ('id', 'title', 'language', 'style'):
            self.text(project.get(key), 'project.' + key)
        if project.get('mode') not in ('planning', 'generative', 'scene_render', 'hybrid'):
            self.issue('project.mode', 'Expected planning, generative, scene_render, or hybrid.')
        self.fps = self.rate(project.get('fps'), 'project.fps')
        for key in ('target_frames', 'width', 'height', 'audio_sample_rate'):
            self.integer(project.get(key), 'project.' + key, 1)
        target = project.get('target_frames')
        stages = self.obj(data.get('stages'), 'stages')
        for stage in STAGES:
            self.state(stages.get(stage), 'stages.' + stage, STAGE_STATES)
        for name in ('capabilities', 'decisions'):
            for i, value in enumerate(self.array(data.get(name), name)):
                self.obj(value, f'{name}[{i}]')
        budget = self.obj(data.get('budget'), 'budget')
        for key in ('max_cost', 'spent'):
            value = budget.get(key)
            if key == 'max_cost' and value is None:
                self.issue('budget.max_cost', 'Unknown cost ceiling is not permission to spend.', True)
            elif type(value) not in (int, float) or (type(value) is float and not math.isfinite(value)) or value < 0:
                self.issue('budget.' + key, 'Expected a finite nonnegative number' + (' or null.' if key == 'max_cost' else '.'))
        self.integer(budget.get('max_retries_per_shot'), 'budget.max_retries_per_shot')
        ceiling, spent = budget.get('max_cost'), budget.get('spent')
        if type(ceiling) in (int, float) and type(spent) in (int, float) and spent > ceiling:
            self.issue('budget.spent', 'Declared spending exceeds the stated cost ceiling.')
        if budget.get('currency') is not None:
            self.text(budget['currency'], 'budget.currency')
        for key in ('container', 'video_codec'):
            if key in project:
                self.text(project[key], 'project.' + key)
        asset_ids = set()
        for i, raw in enumerate(self.array(data.get('assets'), 'assets')):
            path = f'assets[{i}]'
            asset = self.obj(raw, path)
            identity = self.identifier(asset.get('id'), path + '.id')
            if identity:
                asset_ids.add(identity)
            self.text(asset.get('kind'), path + '.kind')
            self.integer(asset.get('version'), path + '.version', 1)
            self.state(asset.get('status'), path + '.status')
            if 'path' not in asset:
                self.issue(path + '.path', 'Required field; use null while pending.')
            self.file(asset.get('path'), path + '.path', in_states(asset.get('status'), REAL_MEDIA))
        shots = self.array(data.get('shots'), 'shots')
        self.shot_checks(shots, asset_ids)
        if not shots:
            self.issue('shots', 'No shots are defined.', not self.timing)
        if self.timing and type(target) is int and self.total != target:
            self.issue('shots', f'Timeline totals {self.total} frames; project target is {target}.')
        active_audio = 0
        for i, raw in enumerate(self.array(data.get('audio'), 'audio')):
            path = f'audio[{i}]'
            cue = self.obj(raw, path)
            self.identifier(cue.get('id'), path + '.id')
            self.text(cue.get('kind'), path + '.kind')
            self.state(cue.get('status'), path + '.status')
            start = self.integer(cue.get('start_frame'), path + '.start_frame')
            duration = self.integer(cue.get('duration_frames'), path + '.duration_frames', 1)
            active = cue.get('active', True)
            if type(active) is not bool:
                self.issue(path + '.active', 'Expected a boolean when provided.')
            if 'path' not in cue:
                self.issue(path + '.path', 'Required field; use null while pending.')
            self.file(cue.get('path'), path + '.path', in_states(cue.get('status'), REAL_MEDIA) or (self.delivery and active is True))
            if active is True:
                active_audio += 1
                if self.delivery and not in_states(cue.get('status'), {'reviewed', 'locked'}):
                    self.issue(path + '.status', 'Delivery requires active audio to be reviewed or locked.')
                if self.delivery and all(type(x) is int for x in (start, duration, target)) and start + duration > target:
                    self.issue(path, 'Active audio extends beyond the project timeline.')
        if self.delivery:
            for stage in ('animation', 'edit', 'qa'):
                if not in_states(stages.get(stage), {'reviewed', 'locked'}):
                    self.issue('stages.' + stage, 'Delivery requires this stage to be reviewed or locked.')
            if active_audio and not in_states(stages.get('audio'), {'reviewed', 'locked'}):
                self.issue('stages.audio', 'Active audio requires the audio stage to be reviewed or locked.')
        if self.delivery and not active_audio:
            decisions = data.get('decisions') if isinstance(data.get('decisions'), list) else []
            explained = any(isinstance(d, dict) and d.get('choice') == 'intentional_silence'
                            and isinstance(d.get('reason'), str) and d['reason'].strip()
                            for d in decisions)
            if stages.get('audio') != 'not_applicable' or not explained:
                self.issue('audio', 'No active audio: require audio=not_applicable and a decision with choice=intentional_silence plus a reason.')
        finals = 0
        for i, raw in enumerate(self.array(data.get('deliverables'), 'deliverables')):
            path = f'deliverables[{i}]'
            item = self.obj(raw, path)
            self.identifier(item.get('id'), path + '.id')
            self.text(item.get('kind'), path + '.kind')
            self.state(item.get('status'), path + '.status', OUTPUT_STATES)
            if 'path' not in item:
                self.issue(path + '.path', 'Required field; use null while pending.')
            self.file(item.get('path'), path + '.path', in_states(item.get('status'), {'rendered', 'reviewed', 'delivered'}))
            if self.delivery and item.get('kind') == 'final_video':
                finals += 1
                self.final_checks(item, path, project)
        if self.delivery and not finals:
            self.issue('deliverables', 'Delivery requires at least one final_video.')
        return self

    def final_checks(self, item, path, project):
        if not in_states(item.get('status'), {'reviewed', 'delivered'}):
            self.issue(path + '.status', 'Final video must be reviewed or delivered.')
        self.file(item.get('path'), path + '.path', True)
        spec = self.obj(item.get('spec'), path + '.spec')
        for key in ('width', 'height'):
            value = self.integer(spec.get(key), path + '.spec.' + key, 1)
            if value is not None and value != project.get(key):
                self.issue(path + '.spec.' + key, 'Declared dimension does not match the project.')
        rate = self.rate(spec.get('fps'), path + '.spec.fps')
        if rate and self.fps and rate != self.fps:
            self.issue(path + '.spec.fps', 'Declared frame rate does not match the project.')
        for key in ('container', 'video_codec'):
            value = self.text(spec.get(key), path + '.spec.' + key)
            if value and isinstance(project.get(key), str) and value.lower() != project[key].lower():
                self.issue(path + '.spec.' + key, 'Declared format does not match the optional project target.')
        qa = self.obj(item.get('qa'), path + '.qa')
        for key in ('probe_checked', 'audiovisual_reviewed'):
            if qa.get(key) is not True:
                self.issue(path + '.qa.' + key, 'Actual check must be declared true; this helper cannot perform it.')
        if qa.get('blocking_issues') != []:
            self.issue(path + '.qa.blocking_issues', 'Expected an empty array after resolving blocking issues.')
        evidence = qa.get('evidence')
        if not ((isinstance(evidence, str) and evidence.strip()) or (isinstance(evidence, list) and evidence and all((isinstance(x, str) and x.strip()) or (isinstance(x, dict) and x) for x in evidence))):
            self.issue(path + '.qa.evidence', 'Nonempty inspection evidence is required.')


def initialize(args):
    seconds, fps = Fraction(args.seconds), Fraction(args.fps)
    if seconds <= 0 or fps <= 0 or args.width <= 0 or args.height <= 0:
        raise ValueError('Seconds, fps, width, and height must be positive.')
    if not args.title.strip() or not args.language.strip():
        raise ValueError('Title and language must be nonempty.')
    frames = round(seconds * fps)
    if frames < 1:
        raise ValueError('Requested duration rounds to fewer than one frame.')
    root = Path(args.directory).expanduser().resolve()
    manifest = root / 'production.json'
    if manifest.exists() or manifest.is_symlink():
        raise FileExistsError('Refusing to overwrite existing production.json.')
    template = Path(__file__).resolve().parent.parent / 'assets' / 'production.template.json'
    data = load_json(template)
    data['project'].update(id=re.sub(r'[^a-z0-9-]+', '-', root.name.lower()).strip('-') or 'muse-project',
                           title=args.title, language=args.language, fps={'num': fps.numerator, 'den': fps.denominator},
                           target_frames=frames, width=args.width, height=args.height,
                           requested_seconds=rational(seconds))
    if Fraction(frames, 1) / fps != seconds:
        data['decisions'].append({'date': datetime.now(timezone.utc).isoformat(),
                                  'choice': 'Round runtime once to the nearest whole frame',
                                  'reason': f'Requested {rational(seconds)} seconds; frame-aligned runtime is {rational(Fraction(frames, 1) / fps)} seconds.',
                                  'source': 'init', 'status': 'provisional'})
    root.mkdir(parents=True, exist_ok=True)
    for name in DIRECTORIES:
        folder = root / name
        folder.resolve().relative_to(root)
        folder.mkdir(exist_ok=True)
    with manifest.open('x', encoding='utf-8') as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write('\n')
    return {'ok': True, 'command': 'init', 'manifest': str(manifest), 'target_frames': frames,
            'fps': rational(fps), 'duration_seconds': rational(Fraction(frames, 1) / fps),
            'note': 'Created a planning project. Unknown budget is not spending authorization.'}


class JsonParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps({'ok': False, 'errors': [{'path': 'arguments', 'message': message}]}))
        raise SystemExit(2)


def main():
    parser = JsonParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True, parser_class=JsonParser)
    init = commands.add_parser('init')
    init.add_argument('directory')
    init.add_argument('--title', default='Untitled animation')
    init.add_argument('--seconds', default='60')
    init.add_argument('--fps', default='24')
    init.add_argument('--language', default='en')
    init.add_argument('--width', type=int, default=1920)
    init.add_argument('--height', type=int, default=1080)
    for name in ('validate', 'shot-sheet', 'status'):
        sub = commands.add_parser(name)
        sub.add_argument('manifest')
        if name == 'validate':
            sub.add_argument('--timing', action='store_true')
            sub.add_argument('--delivery', action='store_true')
        elif name == 'shot-sheet':
            sub.add_argument('--output', required=True)
            sub.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    try:
        if args.command == 'init':
            result = initialize(args)
        else:
            source = Path(args.manifest).expanduser().resolve()
            data = load_json(source)
            check = Validator(data, source.parent, getattr(args, 'timing', False), getattr(args, 'delivery', False)).run()
            result = {'ok': not check.errors, 'command': args.command, 'errors': check.errors,
                      'warnings': check.warnings, 'total_frames': check.total, 'limitation': LIMITATION}
            if check.fps:
                result['duration_seconds'] = rational(Fraction(check.total, 1) / check.fps)
            if not check.errors and args.command == 'status':
                result['shot_states'] = dict(Counter(s['status'] for s in data['shots']))
                result['next_incomplete_stage'] = next((s for s in STAGES if data['stages'][s] not in {'reviewed', 'locked', 'not_applicable'}), None)
                result['note'] = 'Stage state is a declaration; inspect exports before reporting film completion.'
            elif not check.errors and args.command == 'shot-sheet':
                output = Path(args.output).expanduser()
                if output.resolve() == source:
                    raise ValueError('CSV output must not overwrite the manifest.')
                fields = ['shot_id', 'sequence_id', 'scene_id', 'start_frame', 'end_frame', 'duration_frames',
                          'transition_in_frames', 'start_seconds', 'end_seconds', 'duration_seconds', 'status', 'selected_take_id', 'path']
                with output.open('w' if args.overwrite else 'x', encoding='utf-8', newline='') as stream:
                    writer = csv.DictWriter(stream, fieldnames=fields)
                    writer.writeheader()
                    for row in check.rows:
                        for name in ('start', 'end', 'duration'):
                            row[name + '_seconds'] = rational(Fraction(row[name + '_frame' if name != 'duration' else 'duration_frames'], 1) / check.fps)
                        writer.writerow(row)
                result['output'] = str(output.resolve())
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result['ok'] else 1
    except (OSError, ValueError, TypeError, KeyError, OverflowError, ZeroDivisionError, RuntimeError) as exc:
        print(json.dumps({'ok': False, 'command': args.command,
                          'errors': [{'path': getattr(args, 'manifest', getattr(args, 'directory', 'arguments')),
                                      'message': str(exc)}]}, indent=2))
        return 1


if __name__ == '__main__':
    sys.exit(main())
