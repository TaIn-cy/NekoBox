#!/usr/bin/env python3
"""Build Chinese release notes from the upstream release JSON.

Usage: make_release_notes.py <upstream_release.json> <version> <output.md>
Translates the upstream changelog to Simplified Chinese via the same
OpenAI-compatible LLM providers as translate_missing.py when keys are set;
falls back to the original changelog text otherwise.
"""
import json, os, re, sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translate_missing import discover_models


def translate(text):
    providers = []
    for prefix in ("LLM", "LLM2"):
        key = os.environ.get(f"{prefix}_API_KEY", "").strip()
        if not key:
            continue
        base = (os.environ.get(f"{prefix}_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        spec = (os.environ.get(f"{prefix}_MODELS") or os.environ.get(f"{prefix}_MODEL") or "auto").strip()
        providers.append((base, key, discover_models(base, key, spec)))
    prompt = (
        "把下面这个 Android 应用的英文更新日志翻译成简体中文，保留 Markdown 结构"
        "（标题、列表、加粗），技术专有名词保留英文（WireGuard、sing-box、DNS、VPN、"
        "TUIC、Hysteria、Shadowsocks、VMess、VLESS、Trojan、Tailscale、Reality）。"
        "只输出译文，不要解释。\n\n" + text)
    for base, key, models in providers:
        for model in models:
            try:
                body = {"model": model, "temperature": 0.2,
                        "messages": [{"role": "user", "content": prompt}]}
                req = urllib.request.Request(
                    f"{base}/chat/completions",
                    data=json.dumps(body).encode(),
                    headers={"Authorization": f"Bearer {key}",
                             "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=300) as r:
                    content = json.load(r)["choices"][0]["message"]["content"].strip()
                if len(content) > 50:
                    print(f"changelog translated via {model}")
                    return content
            except Exception as e:
                print(f"model {model} failed ({e}); trying next")
    print("translation unavailable; keeping original changelog")
    return text


def main():
    src, version, out = sys.argv[1], sys.argv[2], sys.argv[3]
    rel = json.load(open(src))
    body = (rel.get("body") or "").strip()
    url = rel.get("html_url") or f"https://github.com/hawkff/NekoBox/releases/tag/{version}"
    changelog = translate(body) if body else "（上游未提供更新日志）"
    notes = f"""# NekoBox v{version} 中文版

基于上游 [hawkff/NekoBox {version}]({url}) 同步构建，界面简体中文汉化。

## 上游更新内容

{changelog}

## 中文版说明

- 同步上游 {version} 正式版（仅在上游发布新 App 版本时自动同步发版，普通提交不触发）。
- 新增文案已自动翻译为简体中文；遥测（PostHog/Sentry）已禁用。
- 本 fork 使用独立签名：首次安装需先卸载其他签名的 NekoBox，之后可覆盖升级本 fork 版本。
- arm64-v8a 适用于绝大多数现代安卓手机；其余架构按需选择。SHA256SUMS 为校验文件。
"""
    open(out, "w").write(notes)
    print(f"wrote {out} ({len(notes)} chars)")


if __name__ == "__main__":
    main()
