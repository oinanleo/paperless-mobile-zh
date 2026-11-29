#!/usr/bin/env python3
"""补译 Paperless Mobile 里写死在 Dart 代码中的界面字符串。

用法: python3 zh_patch.py <上游仓库根目录>

只替换"看起来是界面文案"的那一行里的字面量，避免误伤表单字段名、
错误 key、自动填充提示等纯技术字符串。
"""

import os
import re
import sys

# 精确字面量 -> 中文。技术性字符串(表单 name、errorText 的 key、
# MIME 类型、autofillHints 等)一律不在此列。
MAP = {
    "Retry": "重试",
    "Could not load tags.": "无法加载标签。",
    "Could not load document.": "无法加载文档。",
    "Error loading cameras": "无法加载摄像头",
    "No cameras found": "未找到可用的摄像头",
    "Error loading custom fields": "无法加载自定义字段",
    "Advanced Scanner Settings": "高级扫描仪设置",
    "Adjust edges": "调整边角",
    "Reset to scan bounds": "重置为扫描范围",
    "Done": "完成",
    "Edit": "编辑",
    "Discard": "放弃",
    "Cancel": "取消",
    "Apply": "应用",
    "Crop": "裁剪",
    "Rotate left": "左旋",
    "Rotate right": "右旋",
    "Enhance": "增强",
    "B & W": "黑白",
    "Greyscale": "灰度",
    "Pending Files": "待处理文件",
    "Discard remaining shared files?": "放弃剩余已分享的文件？",
    "Error Details": "错误详情",
    "Summary": "摘要",
    "Origin": "来源",
    "Report Bug": "报告问题",
    "Report error": "报告错误",
    "Submit": "提交",
    "Short Description": "简短描述",
    "Detailled Description": "详细描述",
    "Copy": "复制",
    "Stack trace copied to clipboard.": "堆栈信息已复制到剪贴板。",
    "Continue without stack trace?": "不附带堆栈信息继续？",
    "Yes, continue": "是，继续",
    "No, copy stack trace": "否，复制堆栈信息",
    "Pick a color!": "选个颜色！",
    "Restoring...": "正在恢复…",
    "OK": "确定",
    "OR": "或",
    "The selected scan page could not be opened.": "无法打开所选的扫描页。",
    "The host could not be reached. Is your device offline?":
        "连不上服务器，设备是否离线？",
    "Onboarding images by ": "引导图来源：",
    " on Freepik.": "（Freepik）",
}

# 只有在这些"界面语境"里才动手
UI = re.compile(
    r"(Text\(|labelText|hintText|helperText|title:|subtitle|message:|"
    r"tooltip|Semantics|SnackBar|showDialog|TextSpan|AppBar|description:|"
    r"errorText|label:|child:|Button|Content)"
)


# ---- 文件级定点补丁：让应用默认就用简体中文，不跟随系统语言 ----
FILE_PATCHES = [
    (
        "lib/main.dart",
        "final deviceLocale = _stringToLocale(Platform.localeName);",
        "final deviceLocale = const Locale('zh');",
    ),
    (
        "lib/main.dart",
        "final locale = _stringToLocale(settings.preferredLocaleSubtag);",
        "final locale = const Locale('zh');",
    ),
    (
        "lib/main.dart",
        "              supportedLocales: const [\n                Locale('en'),",
        "              supportedLocales: const [\n                Locale('zh'),\n                Locale('en'),",
    ),
    (
        "lib/features/settings/view/widgets/language_selection_setting.dart",
        "    'nl': LanguageOption('Nederlands', false),\n  };",
        "    'nl': LanguageOption('Nederlands', false),\n"
        "    'zh': LanguageOption('中文（简体）', true),\n  };",
    ),
    (
        "lib/features/settings/view/widgets/language_selection_setting.dart",
        "_languageOptions[settings.preferredLocaleSubtag]!.name",
        "_languageOptions[settings.preferredLocaleSubtag]?.name ?? '中文（简体）'",
    ),
]


def patch_files(root):
    for rel, old, new in FILE_PATCHES:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            print("[zh_patch] 缺失文件: %s" % rel)
            continue
        with open(path, encoding="utf-8") as fh:
            src = fh.read()
        if old not in src:
            print("[zh_patch] 未命中(上游已改): %s" % rel)
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(src.replace(old, new))
        print("[zh_patch] 默认语言已改为 zh: %s" % rel)


def patch(root):
    lib = os.path.join(root, "lib")
    hit = set()
    total = 0
    changed_files = 0
    for dirpath, _dirnames, filenames in os.walk(lib):
        if "/generated" in dirpath or "/l10n" in dirpath:
            continue
        for name in sorted(filenames):
            if not name.endswith(".dart"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as fh:
                lines = fh.read().split("\n")
            out = []
            touched = False
            for line in lines:
                if UI.search(line):
                    for lit, zh in MAP.items():
                        for q in ("'", '"'):
                            src = q + lit + q
                            if src in line:
                                line = line.replace(src, q + zh + q)
                                hit.add(lit)
                                total += 1
                if line != lines[len(out)]:
                    touched = True
                out.append(line)
            if touched:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write("\n".join(out))
                changed_files += 1
    missing = sorted(set(MAP) - hit)
    print("[zh_patch] 替换 %d 处，涉及 %d 个文件" % (total, changed_files))
    if missing:
        print("[zh_patch] 上游已不存在(可清理): %s" % missing)
    patch_files(root)
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: zh_patch.py <upstream root>")
        sys.exit(2)
    sys.exit(patch(sys.argv[1]))
