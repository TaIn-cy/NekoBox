#!/usr/bin/env python3
"""Translate missing Simplified Chinese strings via an OpenAI-compatible LLM API.

Env: LLM_API_KEY (required to translate), LLM_BASE_URL (default https://api.openai.com/v1),
     LLM_MODEL (default gpt-4o-mini)
Exit codes: 0 = done or nothing missing, 2 = missing strings but no API key, 1 = error.
Prints MISSING=<n> and TRANSLATED=<n> for the workflow.
"""
import glob, json, os, re, sys, time
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
import urllib.request

RES = "app/src/main/res"

def load(path):
    d = {}
    for f in sorted(glob.glob(os.path.join(path, "*.xml"))):
        for el in ET.parse(f).getroot():
            if el.get("name") and el.tag == "string":
                d[el.get("name")] = ("".join(el.itertext()), os.path.basename(f), el.get("translatable"))
    return d

PREF = ["nemotron", "intellect", "deepseek", "qwen", "glm", "gemma", "llama", "mistral"]

def discover_models(base, key, spec):
    """spec: comma list, or 'auto' to fetch /models and pick free text models."""
    if spec and spec != "auto":
        return [m.strip() for m in spec.split(",") if m.strip()]
    try:
        req = urllib.request.Request(f"{base}/models",
                                     headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r).get("data", [])
    except Exception as e:
        print(f"model discovery failed for {base}: {e}")
        return []
    def is_text(m):
        out = m.get("output") or (m.get("architecture") or {}).get("output_modalities") or ["text"]
        return "text" in out
    def is_free(m):
        if m.get("free") or m["id"].endswith(":free"):
            return True
        p = m.get("pricing") or {}
        try:
            return float(p.get("prompt", 1)) == 0 and float(p.get("completion", 1)) == 0
        except (TypeError, ValueError):
            return False
    cands = [m for m in data if is_text(m) and is_free(m)] or [m for m in data if is_text(m)]
    def rank(m):
        i = m["id"].lower()
        pref = next((n for n, w in enumerate(PREF) if w in i), len(PREF))
        return (pref, -(m.get("context_length") or 0))
    return [m["id"] for m in sorted(cands, key=rank)[:8]]


def main():
    en = load(f"{RES}/values")
    zh = load(f"{RES}/values-zh-rCN")
    missing = {k: v for k, v in en.items()
               if k not in zh and v[2] != "false" and re.search(r"[A-Za-z]{2,}", v[0])}
    print(f"MISSING={len(missing)}")
    if not missing:
        print("TRANSLATED=0"); return 0
    providers = []
    for prefix in ("LLM", "LLM2"):
        pkey = os.environ.get(f"{prefix}_API_KEY", "").strip()
        if not pkey:
            continue
        pbase = (os.environ.get(f"{prefix}_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        spec = (os.environ.get(f"{prefix}_MODELS") or os.environ.get(f"{prefix}_MODEL")
                or "auto").strip()
        providers.append((pbase, pkey, spec))
    if not providers:
        print("No LLM API key set; skipping translation.")
        print("TRANSLATED=0"); return 2
    providers = [(b, k, discover_models(b, k, spec)) for b, k, spec in providers]
    for b, _, ms in providers:
        print(f"provider {b}: {len(ms)} models: {', '.join(ms[:8])}")
    items = sorted(missing.items())
    trans = {}
    for i in range(0, len(items), 60):
        batch = dict((k, v[0]) for k, v in items[i:i+60])
        prompt = (
            "Translate these Android app UI strings from English to Simplified Chinese. "
            "Return ONLY a JSON object mapping each key to its translation. "
            "Preserve placeholders exactly (%s, %d, %1$s, %%), \\n escapes, URLs, and "
            "technical proper nouns (WireGuard, sing-box, DNS, VPN, TUIC, Hysteria, "
            "Shadowsocks, VMess, VLESS, Trojan, Tailscale, ECH, Reality). "
            "Use natural concise UI Chinese for a proxy/VPN app "
            "(节点/订阅/路由/分流/直连/代理/入站/出站).\n\n"
            + json.dumps(batch, ensure_ascii=False))
        got = None
        for attempt in range(3):  # free models rate-limit (429): back off, retry whole chain
            if attempt:
                time.sleep(20 * attempt)
            for base, key, models in providers:
             for model in models:  # fallback: each model until one returns valid JSON
                 try:
                     body = {"model": model, "temperature": 0.2,
                             "messages": [{"role": "user", "content": prompt}]}
                     if "openrouter.ai" in base and len(models) > 1:
                         body["models"] = models[:3]  # OpenRouter native fallback routing
                     req = urllib.request.Request(
                         f"{base}/chat/completions",
                         data=json.dumps(body).encode(),
                         headers={"Authorization": f"Bearer {key}",
                                  "Content-Type": "application/json"})
                     with urllib.request.urlopen(req, timeout=300) as r:
                         content = json.load(r)["choices"][0]["message"]["content"]
                     content = re.sub(r"^```(?:json)?|```$", "", content.strip(),
                                      flags=re.M).strip()
                     got = json.loads(content)
                     print(f"batch translated via {model}")
                     break
                 except Exception as e:
                     detail = ""
                     if hasattr(e, "read"):
                         try: detail = e.read().decode()[:300]
                         except Exception: pass
                     print(f"model {model} failed ({e}) {detail}; trying next")
             if got is not None:
                 break
            if got is not None:
                break
        if got is None:
            print("all models failed for a batch; leaving those strings untranslated")
            continue
        for k in batch:
            if k in got and isinstance(got[k], str) and got[k].strip():
                ph = lambda x: sorted(re.findall(
                    r"%(?:\d+\$)?[#0\- +,(]*\d*(?:\.\d+)?[a-zA-Z%]", x))
                if ph(batch[k]) == ph(got[k]):
                    trans[k] = got[k]
                else:
                    print(f"placeholder mismatch, skipped: {k}")
    byfile = {}
    for k, t in trans.items():
        byfile.setdefault(missing[k][1], []).append(k)
    for fname, keys in byfile.items():
        root = ET.parse(f"{RES}/values/{fname}").getroot()
        order = [el.get("name") for el in root if el.tag == "string"]
        keys.sort(key=lambda k: order.index(k) if k in order else 9999)
        lines = [f'    <string name="{k}">{escape(trans[k])}</string>' for k in keys]
        zhpath = f"{RES}/values-zh-rCN/{fname}"
        if os.path.exists(zhpath):
            c = open(zhpath).read()
            open(zhpath, "w").write(c.replace("</resources>", "\n".join(lines) + "\n</resources>"))
        else:
            open(zhpath, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
                                    + "\n".join(lines) + "\n</resources>\n")
    print(f"TRANSLATED={len(trans)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
