#!/usr/bin/env python3
"""检查 intl_zh.arb 相对 intl_en.arb 的翻译覆盖率。

用法： python3 tools/check_zh.py
输出： 缺失 key 列表（上游新增但尚未翻译的字符串）
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
L10N = os.path.join(HERE, "..", "lib", "l10n")


def load(name):
    with open(os.path.join(L10N, name), encoding="utf-8") as f:
        d = json.load(f)
    return {k: v for k, v in d.items() if not k.startswith("@")}


def main():
    en = load("intl_en.arb")
    try:
        zh = load("intl_zh.arb")
    except FileNotFoundError:
        print("intl_zh.arb 不存在")
        return 1

    missing = [k for k in en if k not in zh]
    stale = [k for k in zh if k not in en]

    total = len(en)
    done = total - len(missing)
    print(f"覆盖率 {done}/{total} ({done * 100 // total}%)")
    if missing:
        print("\n未翻译：")
        for k in missing:
            print(f"  {k}\t{en[k]}")
    if stale:
        print("\n上游已删除但仍留在 zh 里的 key：")
        for k in stale:
            print(f"  {k}")
    return 0 if not missing else 2


if __name__ == "__main__":
    sys.exit(main())
