import argparse, json, sys
from .core import analyze_file, render_text

def main(argv=None):
 p=argparse.ArgumentParser(description="Analyze a selected JSON/CSV export locally; output contains no raw values.")
 p.add_argument("input",help="user-selected .json or .csv export")
 p.add_argument("--json",dest="json_path",help="write redacted JSON report to path")
 p.add_argument("--output",help="write redacted readable report to path (default stdout)")
 args=p.parse_args(argv)
 try:
  report=analyze_file(args.input)
  if args.json_path:
   with open(args.json_path,"w",encoding="utf-8") as f: json.dump(report,f,indent=2); f.write("\n")
  text=render_text(report)
  if args.output:
   with open(args.output,"w",encoding="utf-8") as f: f.write(text)
  elif not args.json_path: sys.stdout.write(text)
  return 0
 except (OSError,ValueError,json.JSONDecodeError) as exc:
  print(f"error: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
