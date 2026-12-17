
"""core.py — ARA 1322 Old Photography Archive: metadata completeness and
preservation-risk audit for old-photography catalog records. Pure, deterministic."""
FIELDS = ["id", "title", "year", "process", "creator", "location", "condition", "storageTempC", "storageRhPct"]
CONDITION_PENALTY = {"excellent": 0, "good": 5, "fair": 18, "fragile": 32, "poor": 48}

def _num(rec, key):
    v = rec.get(key)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(f"record {rec.get('id','?')}: {key} must be a number")
    return float(v)

def audit_record(rec):
    if not isinstance(rec, dict):
        raise ValueError("each record must be a JSON object")
    present = [f for f in FIELDS if rec.get(f) not in (None, "")]
    completeness = round(100 * len(present) / len(FIELDS))
    missing = [f for f in FIELDS if f not in present]
    score, actions = 100.0, []
    condition = str(rec.get("condition", "")).lower()
    if condition in CONDITION_PENALTY:
        score -= CONDITION_PENALTY[condition]
        if condition in ("fragile", "poor"):
            actions.append("Rehouse in acid-free sleeve and handle with gloves")
    elif condition:
        raise ValueError(f"record {rec.get('id','?')}: unknown condition '{condition}'")
    if rec.get("storageTempC") not in (None, ""):
        temp = _num(rec, "storageTempC")
        if not -10 <= temp <= 45: raise ValueError("storageTempC out of range -10..45")
        if temp > 21: score -= min(30, (temp - 21) * 4); actions.append(f"Cool storage from {temp:g}C towards 18C or below")
        elif temp > 18: score -= 6
    if rec.get("storageRhPct") not in (None, ""):
        rh = _num(rec, "storageRhPct")
        if not 0 <= rh <= 100: raise ValueError("storageRhPct out of range 0..100")
        if rh > 50: score -= min(30, (rh - 50) * 1.5); actions.append(f"Dehumidify from {rh:g}% RH towards 35-45%")
        elif rh < 25: score -= 10; actions.append("Raise humidity: below 25% RH embrittles gelatin")
    if "nitrate" in str(rec.get("process", "")).lower():
        actions.append("Nitrate film: isolate, cold-store and follow local fire rules")
    if missing:
        score -= len(missing) * 3
        actions.append("Complete missing metadata: " + ", ".join(missing))
    score = max(0, min(100, round(score)))
    band = "stable" if score >= 80 else "watch" if score >= 60 else "at-risk" if score >= 40 else "critical"
    return {"id": rec.get("id", "?"), "title": rec.get("title", ""), "year": rec.get("year"),
            "completenessPct": completeness, "missing": missing, "preservationScore": score,
            "band": band, "actions": actions}

def audit(data):
    records = data.get("records") if isinstance(data, dict) else data
    if not isinstance(records, list) or not records:
        raise ValueError("input must be {\"records\":[...]} with at least one record")
    if len(records) > 500: raise ValueError("at most 500 records per audit")
    results = [audit_record(r) for r in records]
    bands = {b: sum(1 for r in results if r["band"] == b) for b in ("stable", "watch", "at-risk", "critical")}
    avg_c = round(sum(r["completenessPct"] for r in results) / len(results))
    avg_s = round(sum(r["preservationScore"] for r in results) / len(results))
    worst = min(results, key=lambda r: r["preservationScore"])
    summary = [f"{r['id']} · {r['title']} ({r['year']}) — completeness {r['completenessPct']}%, preservation {r['preservationScore']}/100 ({r['band']})"
               + (("; " + "; ".join(r["actions"])) if r["actions"] else "") for r in results]
    summary.append(f"Archive: {len(results)} records, avg completeness {avg_c}%, avg preservation {avg_s}/100; most urgent: {worst['id']}.")
    return {"agente": "ara1322", "records": results, "bands": bands,
            "stats": {"records": len(results), "avgCompletenessPct": avg_c, "avgPreservation": avg_s,
                      "atRiskOrWorse": bands["at-risk"] + bands["critical"]},
            "summary": summary}

DEMO_INPUT = {"records": [
    {"id": "NEG-01", "title": "Harbour at dawn", "year": 1897, "process": "gelatin silver", "creator": "M. Alves", "location": "Box A1", "condition": "good", "storageTempC": 18, "storageRhPct": 38},
    {"id": "NEG-02", "title": "Market square", "year": 1904, "process": "albumen", "creator": "", "location": "Box A1", "condition": "fragile", "storageTempC": 23, "storageRhPct": 58},
    {"id": "NEG-03", "title": "Studio portrait", "year": 1912, "process": "gelatin silver", "creator": "R. Prado", "location": "Box B2", "condition": "poor", "storageTempC": 26, "storageRhPct": 66},
    {"id": "NEG-04", "title": "Railway station", "year": 1926, "process": "nitrate film", "creator": "L. Costa", "location": "Vault C", "condition": "good", "storageTempC": 12, "storageRhPct": 35}]}

def demo():
    return audit(DEMO_INPUT)

def demo_text(result=None):
    r = result or demo()
    return "\n".join(["ARA 1322 · Old Photography Archive — offline demo (fictional fixed records)"] + r["summary"]) + "\n"

def chart_svg(result=None):
    r = result or demo()
    rows = []
    for i, rec in enumerate(r["records"]):
        y = 56 + i * 44; w = round(rec["preservationScore"] * 4.4)
        rows.append(f'<text x="16" y="{y+18}" font-family="sans-serif" font-size="14" fill="#eaf7ff">{rec["id"]} {rec["year"]}</text>'
                    f'<rect x="240" y="{y}" width="{w}" height="24" rx="6" fill="#7dd3fc"/>'
                    f'<text x="{252+w}" y="{y+18}" font-family="sans-serif" font-size="14" fill="#7dd3fc">{rec["preservationScore"]}</text>')
    h = 80 + len(r["records"]) * 44
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" width="760" height="{h}">\n'
            f'<rect width="760" height="{h}" fill="#04121f"/><text x="16" y="34" font-family="sans-serif" font-size="20" font-weight="bold" fill="#eaf7ff">ARA 1322 · preservation scores</text>\n'
            + "\n".join(rows) + "\n</svg>\n")
