
import json,sys
from .core import demo, panel, format_demo, grafico
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    cmd=args[0] if args else "demo"
    lang=args[args.index("--lang")+1] if "--lang" in args else "en"
    try:
        if cmd in ("--version","version"): print("ara1242 1.0.0")
        elif cmd=="demo": print(format_demo(demo(),lang))
        elif cmd=="panel":
            if len(args)<2: print("usage: ara1242 panel <months.json>",file=sys.stderr); return 2
            with open(args[1],encoding="utf-8") as f: print(json.dumps(panel(json.load(f)),indent=1,ensure_ascii=False))
        elif cmd=="grafico":
            svg=grafico(demo())
            if len(args)>1:
                with open(args[1],"w",encoding="utf-8") as f: f.write(svg)
            else: sys.stdout.write(svg)
        elif cmd=="serve":
            from .server import serve; serve()
        else:
            print("usage: ara1242 [demo|panel <file>|grafico [file]|serve|--version] [--lang en|pt|es]",file=sys.stderr); return 2
    except Exception as e:
        print("error:",e,file=sys.stderr); return 1
    return 0
