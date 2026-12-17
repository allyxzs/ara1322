
"""cli.py — CLI of ARA 1322 Old Photography Archive (Arquivo de Fotografia Antiga)."""
import json, sys
from .core import audit, chart_svg, demo, demo_text
from .server import serve, PORTA_PADRAO, VERSAO
HELP = f"""ARA 1322 · Old Photography Archive {VERSAO}
Preserves records and metadata of old photography — local and private.
Usage:
  ./bin/ara1322 demo [--json] [--lang en|pt|es]
  ./bin/ara1322 audit exemplo/registros.json [--json]
  ./bin/ara1322 grafico [out.svg]
  ./bin/ara1322 serve [--porta {PORTA_PADRAO}]
  ./bin/ara1322 --version
Input JSON: {{"records":[{{"id":"NEG-01","title":"...","year":1897,"process":"gelatin silver",
  "creator":"...","location":"Box A1","condition":"good|fair|fragile|poor",
  "storageTempC":18,"storageRhPct":38}}]}}
"""
def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    args, skip = [], False
    for x in argv:
        if skip: skip = False; continue
        if x == "--lang": skip = True; continue
        args.append(x)
    cmd, rest = (args[0] if args else None), args[1:]
    try:
        if cmd in ("--version", "-v"): print(f"ara1322 {VERSAO}")
        elif cmd in (None, "help", "--help"): print(HELP)
        elif cmd == "demo":
            print(json.dumps(demo(), indent=2) if "--json" in rest else demo_text().rstrip())
        elif cmd == "audit":
            if not rest: raise ValueError("audit needs a JSON file")
            with open(rest[0], encoding="utf-8") as f: result = audit(json.load(f))
            print(json.dumps(result, indent=2) if "--json" in rest else "\n".join(result["summary"]))
        elif cmd == "grafico":
            svg = chart_svg()
            if rest:
                with open(rest[0], "w", encoding="utf-8") as f: f.write(svg)
            else: sys.stdout.write(svg)
        elif cmd == "serve":
            serve(int(rest[rest.index("--porta") + 1]) if "--porta" in rest else PORTA_PADRAO)
        else:
            print(f"unknown command: {cmd}\n{HELP}", file=sys.stderr); return 2
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
