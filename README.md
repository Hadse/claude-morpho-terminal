# Claude Morpho Terminal

En minimalistisk statuslinje for [Claude Code](https://claude.com/claude-code) — viser kontekstbruk, tokenforbruk og kostnad med dempede farger og unicode-ikoner.

```
⚡ Opus 4.7   ◆ 12% 1000k   ⎇ main   ◇ 45.2k   $ 0.4200
```

- `⚡`  modellnavn (Claude-modellen som svarer) — dempet magenta
- `◆`  kontekstbruk (% og total størrelse) — dempet cyan
- `⎇`  git branch (skjules om du ikke er i et git-repo) — dempet gul
- `◇`  totalt antall tokens — dempet grå
- `$`  kostnad (bruker Claude Codes offisielle `cost.total_cost_usd` når tilgjengelig, ellers Sonnet-estimat) — dempet grønn

## Installasjon

Krav: Python 3.7+ og Claude Code.

1. Last ned `statusline.py` til en mappe du eier, f.eks. `~/.claude/`:
   ```bash
   curl -o ~/.claude/statusline.py https://raw.githubusercontent.com/hadse/claude-morpho-terminal/main/statusline.py
   ```
   På Windows (PowerShell):
   ```powershell
   Invoke-WebRequest -Uri "https://raw.githubusercontent.com/hadse/claude-morpho-terminal/main/statusline.py" -OutFile "$env:USERPROFILE\.claude\statusline.py"
   ```

2. Aktiver i `~/.claude/settings.json` (eller `.claude/settings.json` per prosjekt):
   ```json
   {
     "statusLine": {
       "type": "command",
       "command": "python \"~/.claude/statusline.py\""
     }
   }
   ```
   På Windows må stien være absolutt og med doble bakstreker, f.eks. `"python \"C:\\Users\\dittnavn\\.claude\\statusline.py\""`.

3. Start en ny Claude Code-sesjon — statuslinjen leses ved oppstart.

## Tilpasning

Fargene styres av ANSI-koder øverst i `statusline.py`:

```python
DIM_CYAN    = '\033[2;36m'   # kontekst
DIM_YELLOW  = '\033[2;33m'   # git branch
DIM_WHITE   = '\033[2;37m'   # tokens
DIM_GREEN   = '\033[2;32m'   # kostnad
DIM_MAGENTA = '\033[2;35m'   # modell
```

Bytt tallet etter `2;` til ønsket ANSI-farge (31 rød, 32 grønn, 33 gul, 34 blå, 35 magenta, 36 cyan, 37 hvit). Fjern `2;` for full styrke i stedet for dempet.

Skriptet foretrekker `cost.total_cost_usd` fra Claude Codes statusline-JSON. Hvis det feltet ikke er tilgjengelig, faller den tilbake til et estimat basert på Claude Sonnet-priser ($3 input / $15 output per million tokens). Bytt konstantene i `cost = ...`-fallback-linjen om du primært bruker en annen modell uten offisielt kostnadsfelt.

## Hvordan det fungerer

Claude Code sender sesjonsdata som JSON på stdin til `statusLine.command`. Skriptet leser kontekstvindu, tokens og beregner kostnad, og skriver én linje til stdout som Claude Code rendrer nederst i terminalen.

## Lisens

MIT
