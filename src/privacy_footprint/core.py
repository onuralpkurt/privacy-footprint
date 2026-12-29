"""Offline, value-redacting scan of user-selected JSON/CSV exports."""
from __future__ import annotations
import csv, json, re
from pathlib import Path

RULES = {
 "email address": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
 "phone number": re.compile(r"(?<!\w)(?:\+?\d[\d ().-]{7,}\d)(?!\w)"),
 "account handle": re.compile(r"(?<!\w)@[A-Za-z0-9_]{2,30}\b"),
 "postal address field": None,
}
SENSITIVE_KEYS = {"email","email_address","phone","phone_number","mobile","address","street_address","birthdate","date_of_birth","birthday","location","precise_location","contacts","friend_list","messages","direct_messages","ip_address","username","handle"}

def _walk(obj, path="$", findings=None):
    if findings is None: findings=[]
    if isinstance(obj, dict):
        for key, value in obj.items():
            normalized=re.sub(r"[^a-z0-9]+","_",str(key).lower()).strip("_")
            if normalized in SENSITIVE_KEYS:
                findings.append({"category": "sensitive data field", "field": f"{path}.{normalized}"})
                if normalized in {"address","street_address"}: findings.append({"category":"postal address field","field":f"{path}.{normalized}"})
            _walk(value,f"{path}.{normalized}",findings)
    elif isinstance(obj,list):
        for i,value in enumerate(obj): _walk(value,f"{path}[{i}]",findings)
    elif isinstance(obj,str):
        for category,pattern in RULES.items():
            if pattern and pattern.search(obj): findings.append({"category":category,"field":path})
    return findings

def read_export(path: str) -> tuple[object,str]:
    p=Path(path)
    if p.suffix.lower()==".csv":
        with p.open(newline="",encoding="utf-8-sig") as f: return list(csv.DictReader(f)),"csv"
    if p.suffix.lower()==".json":
        with p.open(encoding="utf-8") as f: return json.load(f),"json"
    raise ValueError("Supported inputs are .json and .csv")

def analyze(data: object, source_format: str) -> dict:
    findings=_walk(data)
    counts={}
    for finding in findings: counts[finding["category"]]=counts.get(finding["category"],0)+1
    # Output carries structural field paths, not data values. Source path is deliberately omitted.
    return {"report_version":1,"input_format":source_format,"privacy_note":"Offline analysis; raw values are never included in this report.","finding_count":len(findings),"categories":[{"category":k,"occurrences":v} for k,v in sorted(counts.items())],"findings":findings}

def analyze_file(path: str) -> dict:
    data,fmt=read_export(path)
    return analyze(data,fmt)

def render_text(report: dict) -> str:
    lines=["Privacy Footprint — local redacted report", "", report["privacy_note"], f"Format: {report['input_format']}",f"Findings: {report['finding_count']}","", "Categories:"]
    if report["categories"]:
        lines += [f"- {x['category']}: {x['occurrences']}" for x in report["categories"]]
    else: lines.append("- No matching categories found (this is not proof of absence).")
    lines += ["", "Field locations (no values shown):"]
    lines += [f"- {x['category']} at {x['field']}" for x in report["findings"]]
    return "\n".join(lines)+"\n"
