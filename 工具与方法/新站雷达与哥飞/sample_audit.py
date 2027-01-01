"""Offline audit of ejfkdev's public CSV. Print aggregates only, never visit a listed site."""
import argparse
import csv
import re
import sys
from collections import Counter
from datetime import datetime

TOPICS = {
    "eyebrow": ("eyebrow",),
    "calculator": ("calculator",),
    "arcana + calculator": ("arcana", "calculator"),
    "generator": ("generator",),
    "converter": ("converter",),
    "bank statement": ("bank statement",),
    "wiki": ("wiki",),
}
GAME = re.compile(r"\b(?:game|games|play)\b", re.ASCII)


def read_rows(stream):
    reader = csv.DictReader(stream)
    required = {"domain", "title", "ns_records", "registered_at", "first_cert_at"}
    missing = required.difference(reader.fieldnames or [])
    if missing:
        raise ValueError("缺少列 " + ", ".join(sorted(missing)))
    domains = {}
    count = 0
    for row in reader:
        count += 1
        domain = (row["domain"] or "").strip().lower().rstrip(".")
        if not domain:
            raise ValueError(f"第 {reader.line_num} 行缺域名")
        if domain in domains:
            continue
        title = (row["title"] or "").casefold().strip()
        names = frozenset(ns.strip().lower().rstrip(".") for ns in
                          (row["ns_records"] or "").split(",") if ns.strip())
        reg, cert = (datetime.fromisoformat(row[k]) if row[k] else None
                     for k in ("registered_at", "first_cert_at"))
        domains[domain] = (title, names, reg, cert)
    return count, list(domains.values())


def report(count, rows):
    print(f"行数 {count}，唯一域名 {len(rows)}，非空标题 {sum(bool(r[0]) for r in rows)}")
    print("首证时间字面早于注册时间", sum(1 for _, _, r, c in rows if r and c and c < r))
    print("注册日期分布", sorted(Counter(str(r.date()) for _, _, r, _ in rows if r).items()))
    print("标题包含（可重叠） | 域名 | NS 组合 | 最大组合 | 游戏提示词 | 注册日峰值及数量")
    for label, words in {"全部": (), **TOPICS}.items():
        hits = [r for r in rows if all(w in r[0] for w in words)]
        pairs = Counter(ns for _, ns, _, _ in hits if len(ns) == 2)
        peak = Counter(r.date().isoformat() for _, _, r, _ in hits if r)
        best = sorted(peak.items(), key=lambda pair: (-pair[1], pair[0]))[:1]
        day = "%s × %d" % best[0] if best else "—"
        games = sum(bool(GAME.search(r[0])) for r in hits)
        print(label, len(hits), len(pairs), max(pairs.values(), default=0), games, day, sep=" | ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="CSV 文件路径，或 - 从标准输入读取")
    args = parser.parse_args()
    if args.csv_path == "-":
        sys.stdin.reconfigure(encoding="utf-8-sig")
        report(*read_rows(sys.stdin))
    else:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as source:
            report(*read_rows(source))
