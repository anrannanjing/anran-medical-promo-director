#!/usr/bin/env python3
"""Draft-level compliance screen for medical promotion copy.

Flags absolute claims, unattributed numbers, cross-trial superiority wording,
and patient-facing prescription risks for human review. Passing is NOT approval.
"""
import re
import sys
from pathlib import Path

ABSOLUTE_TERMS = [
    "根治", "治愈率100%", "100%有效", "最安全", "最强效", "最佳疗效",
    "无副作用", "绝对安全", "唯一有效", "完全没有风险", "保证治愈",
]

CROSS_TRIAL_CLAIMS = [
    "显著优于", "明显优于", "头对头优效", "全面优于", "优于竞品",
]

PATIENT_RISK = ["遵医嘱", "勿自行调整", "自行停药", "自行加量"]

SOURCE_HINTS = ["指南", "共识", "说明书", "文献", "研究", "DOI", "来源", "出处", "PMID", "NCT", "药监"]

NUMBER_RE = re.compile(r"(?<![\w])\d+(?:\.\d+)?\s*(?:%|％|mg|mL|ml|g|例|周|月|年|个月|倍|次/天|分)")


def screen(text: str) -> list[str]:
    findings: list[str] = []
    for term in ABSOLUTE_TERMS:
        if term in text:
            findings.append(f"[绝对化用语] 命中「{term}」，须删除或改为有证据支撑的审慎表述")
    for term in CROSS_TRIAL_CLAIMS:
        if term in text:
            findings.append(f"[跨研究/竞品比较] 命中「{term}」，须核实是否头对头；非头对头须加声明，不得写优效")
    if "优于" in text and "非头对头" not in text and "头对头" not in text:
        findings.append("[比较口径] 出现「优于」但未声明头对头或非头对头，须补充口径说明")
    has_numbers = bool(NUMBER_RE.search(text))
    has_source = any(hint in text for hint in SOURCE_HINTS)
    if has_numbers and not has_source:
        findings.append("[信源缺失] 文案含量化数字但未出现指南/文献/说明书等来源提示，须补标出处")
    if has_numbers and not re.search(r"(来源|出处|文献|指南|共识|说明书|DOI|PMID|NCT)[^\n]{0,40}\d|\[\d+\]", text):
        findings.append("[信源闭环] 请核对每个数字是否都有对应脚注、编号或明确出处")
    if not any(term in text for term in PATIENT_RISK) and any(k in text for k in ["处方", "用药指导", "患者版", "服用"]):
        findings.append("[患者端提示] 面向患者的处方相关内容应包含「遵医嘱，勿自行调整」")
    for placeholder in ["TODO", "TBD", "待补充", "XX", "占位"]:
        if placeholder in text:
            findings.append(f"[未清理占位] 命中「{placeholder}」，定稿前须清零")
    return findings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python compliance_check.py <file.md|file.txt>")
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"File not found: {path}")
        return 2
    text = path.read_text(encoding="utf-8", errors="replace")
    findings = screen(text)
    print(f"Screened: {path} ({len(text)} chars)")
    if not findings:
        print("No automated flags. Still requires medical/legal/compliance review.")
        return 0
    print(f"{len(findings)} item(s) for human review:")
    for item in findings:
        print(" - " + item)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
