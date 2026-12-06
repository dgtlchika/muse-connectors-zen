#!/usr/bin/env python3
"""connectors/*.md の YAML メタデータから index/ の一覧を生成する。

生成物:
  index/README.md      … カテゴリ別表・検証レベル集計・鮮度フラグ
  index/counts.json    … 件数の機械可読サマリー（README との一致確認用）
"""
import glob
import json
import os
from datetime import date, datetime

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONNECTORS = os.path.join(BASE, "connectors")
INDEX = os.path.join(BASE, "index")

CATEGORIES = [
    ("mail", "メール・メッセージ"),
    ("schedule", "予定・タスク"),
    ("docs", "文書・ストレージ"),
    ("dev", "開発"),
    ("sns", "SNS・発信"),
    ("research", "調査・検索"),
    ("media", "生成（画像・動画・音声）"),
    ("commerce", "EC・決済"),
    ("travel", "旅行・場所"),
    ("health", "健康"),
    ("device", "デバイス・スマートホーム"),
    ("auto", "自動化・その他"),
]
CAT_LABEL = dict(CATEGORIES)
LEVELS = ["L3", "L2", "L1", "L0"]


def load_entries():
    entries = []
    for path in sorted(glob.glob(os.path.join(CONNECTORS, "*.md"))):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if not text.startswith("---"):
            raise SystemExit(f"front matter missing: {path}")
        meta = yaml.safe_load(text.split("---", 2)[1])
        meta["_file"] = os.path.basename(path)
        entries.append(meta)
    return entries


def as_date(v):
    if v is None:
        return None
    if isinstance(v, date):
        return v
    return datetime.strptime(str(v), "%Y-%m-%d").date()


def freshness(meta, today):
    lv = as_date(meta.get("last_verified"))
    if lv is None:
        return "—"
    age = (today - lv).days
    if age > 90:
        return "Stale"
    if age > 30:
        return "要再確認"
    return " fresh "


def main():
    today = date.today()
    entries = load_entries()
    counts = {
        "total": len(entries),
        "by_level": {lv: sum(1 for e in entries if e.get("verification_level") == lv) for lv in LEVELS},
        "by_category": {
            key: sum(1 for e in entries if e.get("category") == key) for key, _ in CATEGORIES
        },
        "generated_at": today.isoformat(),
    }
    os.makedirs(INDEX, exist_ok=True)
    with open(os.path.join(INDEX, "counts.json"), "w", encoding="utf-8") as f:
        json.dump(counts, f, ensure_ascii=False, indent=1)

    lines = []
    lines.append("# コネクタ一覧（自動生成）")
    lines.append("")
    lines.append(f"生成日: {today.isoformat()} ／ 総件数: **{counts['total']}**")
    lines.append("")
    lines.append("## 検証レベル集計")
    lines.append("")
    lines.append("| レベル | 件数 | 意味 |")
    lines.append("|---|---:|---|")
    meanings = {
        "L3": "実測バッジ（強）: 業務ワークフローで実働確認済み",
        "L2": "実測バッジ: 操作レベルで確認済み",
        "L1": "接続状態の表示のみ確認",
        "L0": "紹介のみ（実測なし）",
    }
    for lv in LEVELS:
        lines.append(f"| {lv} | {counts['by_level'][lv]} | {meanings[lv]} |")
    lines.append("")
    for key, label in CATEGORIES:
        rows = [e for e in entries if e.get("category") == key]
        lines.append(f"## {label}（{len(rows)}件）")
        lines.append("")
        lines.append("| サービス | レベル | 最終確認日 | 認証 | 鮮度 |")
        lines.append("|---|---|---|---|---|")
        for e in sorted(rows, key=lambda x: str(x.get("service", "")).lower()):
            slug = e.get("slug") or e["_file"][:-3]
            lv_date = e.get("last_verified") or "—"
            lines.append(
                f"| [{e.get('service')}](../connectors/{slug}.md) | {e.get('verification_level')} "
                f"| {lv_date} | {e.get('auth_type')} | {freshness(e, today)} |"
            )
        lines.append("")
    unknown = [e for e in entries if e.get("category") not in CAT_LABEL]
    if unknown:
        lines.append(f"## カテゴリ未設定（{len(unknown)}件）")
        lines.append("")
        for e in unknown:
            lines.append(f"- {e.get('service')} ({e.get('slug')})")
        lines.append("")
    with open(os.path.join(INDEX, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(json.dumps(counts, ensure_ascii=False))


if __name__ == "__main__":
    main()
