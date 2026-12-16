#!/usr/bin/env python3
"""Print the human side of Claude Code transcripts, compactly, for taste mining.

Each human turn comes with the tail of the assistant message it answers, so a reaction like
"that looks worse" keeps its referent. Headless sessions with no human turns are skipped.

Usage:
  extract_turns.py <file-or-dir> [...] [--since YYYY-MM-DD] [--context 500] [--min-chars 12]
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime

REMINDER = re.compile(r'<system-reminder>.*?</system-reminder>', re.S)
NOISE = re.compile(r'<(command-[a-z-]+|local-command-[a-z-]+|task-notification|agent-message)[^>]*>.*?</\1>', re.S)


def text_of(content):
    if isinstance(content, str):
        return content
    parts = []
    for block in content or []:
        if block.get('type') == 'text':
            parts.append(block.get('text', ''))
    return '\n'.join(parts)


def answered_questions(content):
    """AskUserQuestion results carry the human's picks and free-text notes."""
    out = []
    for block in content if isinstance(content, list) else []:
        if block.get('type') != 'tool_result':
            continue
        body = block.get('content')
        body = text_of(body) if isinstance(body, list) else (body or '')
        if 'answered' in body and ('"=' in body or 'questions have been answered' in body):
            out.append(body.strip())
    return out


def clean(s):
    s = REMINDER.sub('', s)
    s = NOISE.sub('', s)
    return s.strip()


def session_turns(path, since, context, min_chars):
    turns, last_assistant = [], ''
    with open(path, errors='replace') as fh:
        for line in fh:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            ts = e.get('timestamp', '')[:10]
            msg = e.get('message') or {}
            if e.get('type') == 'assistant':
                t = text_of(msg.get('content'))
                if t.strip():
                    last_assistant = t.strip()
                continue
            if e.get('type') != 'user' or e.get('isMeta') or e.get('isSidechain'):
                continue
            if since and ts and ts < since:
                continue
            content = msg.get('content')
            human = clean(text_of(content)) if not isinstance(content, list) or any(
                b.get('type') == 'text' for b in content) else ''
            picks = answered_questions(content)
            for said in ([human] if len(human) >= min_chars else []) + picks:
                if said.startswith(('This session is being continued', 'Caveat:', 'Another Claude session sent a message',
                                    '[SYSTEM NOTIFICATION', 'Tool loaded')) or '[Subagent hand-back]' in said:
                    continue
                turns.append((ts, last_assistant[-context:], said))
    return turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--since')
    ap.add_argument('--context', type=int, default=500)
    ap.add_argument('--min-chars', type=int, default=12)
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                files += [os.path.join(root, n) for n in names if n.endswith('.jsonl') and '/subagents/' not in os.path.join(root, n)]
        else:
            files.append(p)
    files.sort(key=os.path.getmtime)
    for f in files:
        if a.since and datetime.fromtimestamp(os.path.getmtime(f)).strftime('%Y-%m-%d') < a.since:
            continue
        turns = session_turns(f, a.since, a.context, a.min_chars)
        if not turns:
            continue
        print(f'\n## session {os.path.basename(f)[:8]} · {os.path.basename(os.path.dirname(f))}')
        for ts, ctx, said in turns:
            print(f'\n### {ts}')
            if ctx:
                print('> assistant (tail): ' + ctx.replace('\n', ' ')[-a.context:])
            print('MATT: ' + said)


if __name__ == '__main__':
    sys.exit(main())
