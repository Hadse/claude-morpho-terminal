import sys
import json

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

DIM_CYAN  = '\033[2;36m'
DIM       = '\033[2;37m'
DIM_GREEN = '\033[2;32m'
RESET     = '\033[0m'

try:
    raw = sys.stdin.buffer.read()
    raw = raw.lstrip(b'\xef\xbb\xbf')
    data = json.loads(raw.decode('utf-8'))
except Exception:
    sys.exit(0)

cw = data.get('context_window', {})
used_pct  = cw.get('used_percentage')
ctx_size  = cw.get('context_window_size')
total_in  = int(cw.get('total_input_tokens') or 0)
total_out = int(cw.get('total_output_tokens') or 0)

parts = []

if used_pct is not None and ctx_size:
    ctx_k   = f"{int(ctx_size) // 1000}k"
    pct_int = int(round(float(used_pct)))
    parts.append(f"{DIM_CYAN}◆ {pct_int}% {ctx_k}{RESET}")

total_tokens = total_in + total_out
if total_tokens > 0:
    if total_tokens >= 1_000_000:
        tok_fmt = f"{total_tokens/1_000_000:.2f}M"
    elif total_tokens >= 1_000:
        tok_fmt = f"{total_tokens/1_000:.1f}k"
    else:
        tok_fmt = str(total_tokens)
    parts.append(f"{DIM}◇ {tok_fmt}{RESET}")

if total_tokens > 0:
    cost = (total_in * 3 / 1_000_000) + (total_out * 15 / 1_000_000)
    if cost > 0.00005:
        parts.append(f"{DIM_GREEN}$ {cost:.4f}{RESET}")

if parts:
    print("   ".join(parts), end="")
