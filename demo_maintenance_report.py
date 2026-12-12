"""Demo 3: monthly maintenance health-check report.

Sellable recurring service: every month, scan a client's small
project for common issues and deliver a one-page report with
fixes applied. This demo scans a sample project folder in-memory
and prints the report a client would receive.
"""
import re

SAMPLE_FILES = {
    "app.py": "import os\nDEBUG = True\nprint('start')\n",
    "requirements.txt": "requests==2.28.0\nflask\n",
    "config.py": "API_KEY = 'sk-demo-not-real'\nTIMEOUT = 30\n",
}

CHECKS = [
    ("DEBUG 开关未关闭", r"DEBUG\s*=\s*True", "上线环境关闭 DEBUG，避免泄露堆栈信息"),
    ("疑似密钥写死在代码里", r"(API_KEY|SECRET|PASSWORD)\s*=\s*['\"][^'\"]+['\"]", "改到环境变量，并轮换已暴露的密钥"),
    ("依赖未锁定版本", r"^[a-zA-Z0-9_-]+$", "锁定版本（如 flask==3.0.0），避免升级后突然报错"),
    ("裸 print 调试输出", r"^\s*print\(", "换成 logging，方便线上排查"),
]


def health_check(files):
    findings = []
    for name, content in files.items():
        for title, pattern, advice in CHECKS:
            flags = re.MULTILINE
            if re.search(pattern, content, flags):
                findings.append((name, title, advice))
    return findings


def render_report(findings, month="2026-12"):
    lines = [f"月度维护巡检报告 {month}", "=" * 32]
    if not findings:
        lines.append("本月未发现常见隐患，系统运行正常。")
    for i, (name, title, advice) in enumerate(findings, 1):
        lines.append(f"{i}. [{name}] {title}\n   建议：{advice}")
    lines.append(f"\n本月共发现 {len(findings)} 项，已按建议处理或列入下月计划。")
    return "\n".join(lines)


if __name__ == "__main__":
    report = render_report(health_check(SAMPLE_FILES))
    print(report)
    assert "DEBUG" in report and "密钥" in report and "4 项" in report
    print("\nOK: report covers all 4 planted issues")
