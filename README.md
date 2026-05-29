# Claude Morpho Terminal

En minimalistisk statuslinje for [Claude Code](https://claude.com/claude-code) — viser kontekstbruk, tokenforbruk og kostnad med dempede farger og unicode-ikoner.

```
◆ 12% 200k   ◇ 45.2k   $ 0.1980
```

- `◆`  kontekstbruk (% og total størrelse) — dempet cyan
- `◇`  totalt antall tokens — dempet grå
- `$`  estimert kostnad — dempet grønn

## Installasjon

Krav: Python 3.7+ og Claude Code.

1. Last ned `statusline.py` til en mappe du eier, f.eks. `~/.claude/`:
   ```bash
   curl -o ~/.claude/statusline.py https://raw.githubusercontent.com/<din-bruker>/claude-morpho-terminal/main/statusline.py
   ```
   På Windows (PowerShell):
   ```powershell
   Invoke-WebRequest -Uri "https://raw.githubusercontent.com/<din-bruker>/claude-morpho-terminal/main/statusline.py" -OutFile "$env:USERPROFILE\.claude\statusline.py"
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
DIM_CYAN  = '\033[2;36m'   # kontekst
DIM       = '\033[2;37m'   # tokens
DIM_GREEN = '\033[2;32m'   # kostnad
```

Bytt tallet etter `2;` til ønsket ANSI-farge (31 rød, 32 grønn, 33 gul, 34 blå, 35 magenta, 36 cyan, 37 hvit). Fjern `2;` for full styrke i stedet for dempet.

Kostnadsestimatet bruker prising for Claude Sonnet ($3 input / $15 output per million tokens). Juster konstantene i `cost = ...`-linjen om du bruker en annen modell.

## Hvordan det fungerer

Claude Code sender sesjonsdata som JSON på stdin til `statusLine.command`. Skriptet leser kontekstvindu, tokens og beregner kostnad, og skriver én linje til stdout som Claude Code rendrer nederst i terminalen.

## Lisens

MIT
