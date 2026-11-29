#!/usr/bin/env python3
"""Record UGC production timestamps without provider side effects."""
import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path


def now():
    return datetime.now(timezone.utc).isoformat()


def seconds(a, b):
    return (datetime.fromisoformat(b.replace('Z', '+00:00')) -
            datetime.fromisoformat(a.replace('Z', '+00:00'))).total_seconds()


def summary(data):
    events = data.get('events', [])
    first = {}
    for event in events:
        first.setdefault(event['event'], event['utc'])
    pairs = {
        'elapsed_seconds': ('run_started', 'run_completed'),
        'first_main_seconds': ('run_started', 'first_main_ready'),
        'initial_provider_wait_seconds': ('submitted', 'source_ready'),
        'app_seconds': ('app_started', 'app_ready'),
        'finishing_and_qa_seconds': ('finishing_started', 'qa_complete'),
    }
    return {'run_id': data.get('run_id'), 'events': len(events),
            **{key: seconds(first[a], first[b]) if a in first and b in first else None
               for key, (a, b) in pairs.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--file', type=Path, required=True)
    parser.add_argument('--event')
    parser.add_argument('--run-id')
    parser.add_argument('--at', help='Explicit ISO8601 UTC timestamp, otherwise now')
    parser.add_argument('--note', default='')
    args = parser.parse_args()
    data = json.loads(args.file.read_text()) if args.file.exists() else {
        'schema': 'ugc-timing-v1', 'run_id': args.run_id, 'events': []}
    if args.event:
        stamp = args.at or now()
        parsed = datetime.fromisoformat(stamp.replace('Z', '+00:00'))
        if parsed.tzinfo is None:
            parser.error('--at requires a timezone')
        if args.run_id and data.get('run_id') not in (None, args.run_id):
            parser.error('run id differs from existing file')
        data['run_id'] = data.get('run_id') or args.run_id
        data['events'].append({'event': args.event, 'utc': stamp, 'note': args.note})
        args.file.parent.mkdir(parents=True, exist_ok=True)
        temp = args.file.with_name(args.file.name + '.tmp')
        temp.write_text(json.dumps(data, indent=2) + '\n')
        os.replace(temp, args.file)
    print(json.dumps(summary(data), indent=2))


if __name__ == '__main__':
    main()
