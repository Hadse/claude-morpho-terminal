#!/usr/bin/env python3
"""ENIGMA — kontrollsenter for all din aktivitet i Claude Code.

Leser Claude Codes lokale sesjonslogger (~/.claude/projects/**/*.jsonl) og
samler dem til ett oversiktsbilde: sesjoner, meldinger, tokens, kostnad,
modeller, verktoybruk og en oppdeling per prosjekt — rendret i terminalen
med samme dempede estetikk som statuslinjen.

Bruk:
    python enigma.py              # full oversikt
    python enigma.py --days 7     # bare siste 7 dager
    python enigma.py --json       # maskinlesbar JSON i stedet for dashboard
    python enigma.py --dir PATH   # les fra en annen .claude-mappe
"""

import sys
import os
import json
import glob
import argparse
from datetime import datetime, timezone, timedelta

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# Samme dempede palett som statusline.py
DIM_CYAN    = '\033[2;36m'
DIM_YELLOW  = '\033[2;33m'
DIM_WHITE   = '\033[2;37m'
DIM_GREEN   = '\033[2;32m'
DIM_MAGENTA = '\033[2;35m'
DIM_GRAY    = '\033[2;90m'
BOLD        = '\033[1m'
RESET       = '\033[0m'

# Sonnet-priser som fallback nar offisiell kostnad mangler (per million tokens).
PRICE_IN  = 3.0
PRICE_OUT = 15.0


def claude_home(explicit=None):
    """Finn .claude-mappen — eksplisitt, via env, eller standard hjemmemappe."""
    if explicit:
        return os.path.expanduser(explicit)
    env = os.environ.get('CLAUDE_CONFIG_DIR')
    if env:
        return os.path.expanduser(env)
    return os.path.join(os.path.expanduser('~'), '.claude')


def parse_ts(value):
    if not value:
        return None
    try:
        s = str(value).replace('Z', '+00:00')
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except Exception:
        return None


def project_label(path):
    """Gjor en flatet prosjektmappe (-home-user-foo) om til noe lesbart."""
    base = os.path.basename(path)
    if base.startswith('-'):
        return base.lstrip('-').replace('-', '/')
    return base


def fmt_tokens(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}k"
    return str(int(n))


def fmt_cost(c):
    return f"${c:.2f}" if c >= 0.005 else f"${c:.4f}"


def empty_stats():
    return {
        'sessions': set(),
        'messages': 0,
        'user_messages': 0,
        'assistant_messages': 0,
        'tokens_in': 0,
        'tokens_out': 0,
        'cache_read': 0,
        'cache_write': 0,
        'cost': 0.0,
        'uncosted_in': 0,
        'uncosted_out': 0,
        'models': {},
        'tools': {},
        'first': None,
        'last': None,
        'days': {},
    }


def touch_time(stats, dt):
    if dt is None:
        return
    if stats['first'] is None or dt < stats['first']:
        stats['first'] = dt
    if stats['last'] is None or dt > stats['last']:
        stats['last'] = dt
    day = dt.date().isoformat()
    stats['days'][day] = stats['days'].get(day, 0) + 1


def collect(home, cutoff=None):
    projects_dir = os.path.join(home, 'projects')
    files = glob.glob(os.path.join(projects_dir, '**', '*.jsonl'), recursive=True)

    overall = empty_stats()
    per_project = {}

    for fpath in files:
        proj = project_label(os.path.dirname(fpath))
        pstats = per_project.setdefault(proj, empty_stats())

        try:
            f = open(fpath, encoding='utf-8')
        except Exception:
            continue

        with f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                except Exception:
                    continue
                if not isinstance(entry, dict):
                    continue

                dt = parse_ts(entry.get('timestamp'))
                if cutoff is not None and dt is not None and dt < cutoff:
                    continue

                etype = entry.get('type')
                session = entry.get('sessionId') or entry.get('session_id')
                if session:
                    overall['sessions'].add(session)
                    pstats['sessions'].add(session)

                touch_time(overall, dt)
                touch_time(pstats, dt)

                msg = entry.get('message') if isinstance(entry.get('message'), dict) else {}

                if etype in ('user', 'assistant') or msg:
                    overall['messages'] += 1
                    pstats['messages'] += 1
                    role = msg.get('role') or etype
                    if role == 'user':
                        overall['user_messages'] += 1
                        pstats['user_messages'] += 1
                    elif role == 'assistant':
                        overall['assistant_messages'] += 1
                        pstats['assistant_messages'] += 1

                model = msg.get('model')
                if model and model not in ('<synthetic>',):
                    overall['models'][model] = overall['models'].get(model, 0) + 1
                    pstats['models'][model] = pstats['models'].get(model, 0) + 1

                usage = msg.get('usage') if isinstance(msg.get('usage'), dict) else {}
                tin = tout = 0
                if usage:
                    tin  = int(usage.get('input_tokens') or 0)
                    tout = int(usage.get('output_tokens') or 0)
                    cw   = int(usage.get('cache_creation_input_tokens') or 0)
                    cr   = int(usage.get('cache_read_input_tokens') or 0)
                    for st in (overall, pstats):
                        st['tokens_in']  += tin
                        st['tokens_out'] += tout
                        st['cache_write'] += cw
                        st['cache_read']  += cr

                official = None
                if isinstance(entry.get('costUSD'), (int, float)):
                    official = float(entry['costUSD'])
                elif isinstance(entry.get('cost'), dict):
                    val = entry['cost'].get('total_cost_usd')
                    if isinstance(val, (int, float)):
                        official = float(val)
                if official is not None:
                    overall['cost'] += official
                    pstats['cost'] += official
                else:
                    # Ingen offisiell kostnad — merk tokens for estimat senere.
                    overall['uncosted_in']  += tin
                    overall['uncosted_out'] += tout
                    pstats['uncosted_in']  += tin
                    pstats['uncosted_out'] += tout

                # Tell verktoybruk fra assistant-innhold.
                content = msg.get('content')
                if isinstance(content, list):
                    for block in content:
                        if isinstance(block, dict) and block.get('type') == 'tool_use':
                            name = block.get('name') or 'ukjent'
                            overall['tools'][name] = overall['tools'].get(name, 0) + 1
                            pstats['tools'][name] = pstats['tools'].get(name, 0) + 1

    # Legg til estimat for tokens som ikke hadde offisiell kostnad.
    for st in [overall] + list(per_project.values()):
        st['cost'] += (st['uncosted_in'] * PRICE_IN / 1_000_000
                       + st['uncosted_out'] * PRICE_OUT / 1_000_000)

    return overall, per_project


def to_jsonable(stats):
    out = dict(stats)
    out['sessions'] = len(stats['sessions'])
    out['first'] = stats['first'].isoformat() if stats['first'] else None
    out['last'] = stats['last'].isoformat() if stats['last'] else None
    return out


def sparkline(days, width=14):
    """Sma soyler for aktivitet de siste `width` dagene fram til i dag."""
    blocks = ' ▁▂▃▄▅▆▇█'
    today = datetime.now(timezone.utc).date()
    series = []
    for i in range(width - 1, -1, -1):
        d = (today - timedelta(days=i)).isoformat()
        series.append(days.get(d, 0))
    peak = max(series) if series else 0
    if peak == 0:
        return blocks[0] * width
    out = []
    for v in series:
        idx = int(round(v / peak * (len(blocks) - 1))) if v else 0
        out.append(blocks[idx])
    return ''.join(out)


def bar(value, peak, width=20):
    if peak <= 0:
        return ''
    filled = int(round(value / peak * width))
    return '█' * filled + '░' * (width - filled)


def heading(text):
    return f"{DIM_GRAY}{'─' * 2} {RESET}{BOLD}{text}{RESET} {DIM_GRAY}{'─' * max(2, 46 - len(text))}{RESET}"


def render(overall, per_project, scope_label):
    L = []
    L.append('')
    L.append(f"{DIM_MAGENTA}{BOLD}  ENIGMA{RESET}{DIM_GRAY}  ·  kontrollsenter for Claude Code{RESET}")
    L.append(f"{DIM_GRAY}  {scope_label}{RESET}")
    L.append('')

    if not overall['sessions'] and not overall['messages']:
        L.append(f"{DIM_YELLOW}  Ingen aktivitet funnet.{RESET}")
        L.append(f"{DIM_GRAY}  Sjekk at Claude Code har lagret sesjoner i ~/.claude/projects/{RESET}")
        L.append('')
        return '\n'.join(L)

    total_tok = overall['tokens_in'] + overall['tokens_out']

    L.append(heading('Oversikt'))
    L.append(f"  {DIM_CYAN}◆ Sesjoner{RESET}     {len(overall['sessions'])}")
    L.append(f"  {DIM_CYAN}◇ Meldinger{RESET}    {overall['messages']}  "
             f"{DIM_GRAY}({overall['user_messages']} du · {overall['assistant_messages']} Claude){RESET}")
    L.append(f"  {DIM_WHITE}◇ Tokens{RESET}      {fmt_tokens(total_tok)}  "
             f"{DIM_GRAY}({fmt_tokens(overall['tokens_in'])} inn · {fmt_tokens(overall['tokens_out'])} ut){RESET}")
    if overall['cache_read'] or overall['cache_write']:
        L.append(f"  {DIM_WHITE}◇ Cache{RESET}       {fmt_tokens(overall['cache_read'])} lest · "
                 f"{fmt_tokens(overall['cache_write'])} skrevet")
    L.append(f"  {DIM_GREEN}$ Kostnad{RESET}     {fmt_cost(overall['cost'])}")
    if overall['first'] and overall['last']:
        span = (overall['last'] - overall['first']).days
        L.append(f"  {DIM_YELLOW}⎇ Periode{RESET}     {overall['first'].date()} → "
                 f"{overall['last'].date()}  {DIM_GRAY}({span} dager){RESET}")
    L.append('')

    L.append(heading('Aktivitet (siste 14 dager)'))
    L.append(f"  {DIM_CYAN}{sparkline(overall['days'])}{RESET}")
    L.append('')

    if overall['models']:
        L.append(heading('Modeller'))
        peak = max(overall['models'].values())
        for name, cnt in sorted(overall['models'].items(), key=lambda x: -x[1]):
            L.append(f"  {DIM_MAGENTA}⚡{RESET} {name:<28} {DIM_GRAY}{bar(cnt, peak)}{RESET} {cnt}")
        L.append('')

    if overall['tools']:
        L.append(heading('Mest brukte verktoy'))
        peak = max(overall['tools'].values())
        for name, cnt in sorted(overall['tools'].items(), key=lambda x: -x[1])[:10]:
            L.append(f"  {DIM_YELLOW}▸{RESET} {name:<28} {DIM_GRAY}{bar(cnt, peak)}{RESET} {cnt}")
        L.append('')

    if per_project:
        L.append(heading('Prosjekter'))
        ranked = sorted(per_project.items(),
                        key=lambda x: -(x[1]['tokens_in'] + x[1]['tokens_out']))
        for proj, st in ranked[:12]:
            tok = st['tokens_in'] + st['tokens_out']
            L.append(f"  {DIM_CYAN}◆{RESET} {proj}")
            L.append(f"    {DIM_GRAY}{len(st['sessions'])} sesj · {st['messages']} mld · "
                     f"{fmt_tokens(tok)} tok · {fmt_cost(st['cost'])}{RESET}")
        L.append('')

    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(description='ENIGMA — kontrollsenter for Claude Code')
    ap.add_argument('--days', type=int, default=None,
                    help='begrens til siste N dager')
    ap.add_argument('--json', action='store_true',
                    help='skriv maskinlesbar JSON i stedet for dashboard')
    ap.add_argument('--dir', default=None,
                    help='sti til .claude-mappen (standard: ~/.claude)')
    args = ap.parse_args()

    home = claude_home(args.dir)

    cutoff = None
    scope_label = 'all aktivitet'
    if args.days:
        cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)
        scope_label = f'siste {args.days} dager'

    if not os.path.isdir(os.path.join(home, 'projects')):
        if args.json:
            print(json.dumps({'error': f'fant ikke {home}/projects'}))
        else:
            print(f"{DIM_YELLOW}Fant ingen sesjonslogger i {home}/projects{RESET}")
        return 1

    overall, per_project = collect(home, cutoff)

    if args.json:
        payload = {
            'scope': scope_label,
            'overall': to_jsonable(overall),
            'projects': {p: to_jsonable(s) for p, s in per_project.items()},
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(render(overall, per_project, scope_label))
    return 0


if __name__ == '__main__':
    sys.exit(main())
