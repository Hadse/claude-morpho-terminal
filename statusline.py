import sys
import json
import os

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

DIM_CYAN    = '\033[2;36m'
DIM_YELLOW  = '\033[2;33m'
DIM_WHITE   = '\033[2;37m'
DIM_GREEN   = '\033[2;32m'
DIM_MAGENTA = '\033[2;35m'
RESET       = '\033[0m'


def get_git_branch(start):
    if not start:
        return ''
    try:
        d = os.path.abspath(start)
    except Exception:
        return ''
    while True:
        head = os.path.join(d, '.git', 'HEAD')
        if os.path.isfile(head):
            try:
                with open(head, encoding='utf-8') as f:
                    line = f.read().strip()
            except Exception:
                return ''
            if line.startswith('ref: refs/heads/'):
                return line[16:]
            return line[:7]
        parent = os.path.dirname(d)
        if parent == d:
            return ''
        d = parent


try:
    raw = sys.stdin.buffer.read()
    raw = raw.lstrip(b'\xef\xbb\xbf')
    data = json.loads(raw.decode('utf-8'))
except Exception:
    sys.exit(0)

parts = []

model = (data.get('model') or {}).get('display_name') or ''
if model:
    parts.append(f"{DIM_MAGENTA}⚡ {model}{RESET}")

cw = data.get('context_window', {})
used_pct  = cw.get('used_percentage')
ctx_size  = cw.get('context_window_size')
total_in  = int(cw.get('total_input_tokens') or 0)
total_out = int(cw.get('total_output_tokens') or 0)

if used_pct is not None and ctx_size:
    ctx_k   = f"{int(ctx_size) // 1000}k"
    pct_int = int(round(float(used_pct)))
    parts.append(f"{DIM_CYAN}◆ {pct_int}% {ctx_k}{RESET}")

cwd = data.get('cwd') or (data.get('workspace') or {}).get('current_dir') or ''
branch = get_git_branch(cwd)
if branch:
    parts.append(f"{DIM_YELLOW}⎇ {branch}{RESET}")

total_tokens = total_in + total_out
if total_tokens > 0:
    if total_tokens >= 1_000_000:
        tok_fmt = f"{total_tokens/1_000_000:.2f}M"
    elif total_tokens >= 1_000:
        tok_fmt = f"{total_tokens/1_000:.1f}k"
    else:
        tok_fmt = str(total_tokens)
    parts.append(f"{DIM_WHITE}◇ {tok_fmt}{RESET}")

official_cost = (data.get('cost') or {}).get('total_cost_usd')
if isinstance(official_cost, (int, float)) and official_cost > 0:
    cost = float(official_cost)
elif total_tokens > 0:
    cost = (total_in * 3 / 1_000_000) + (total_out * 15 / 1_000_000)
else:
    cost = 0

if cost > 0.00005:
    parts.append(f"{DIM_GREEN}$ {cost:.4f}{RESET}")

if parts:
    print("   ".join(parts), end="")
