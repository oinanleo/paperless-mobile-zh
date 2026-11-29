# Paperless Mobile（简体中文）

Paperless-ngx 的安卓客户端 [astubenbord/paperless-mobile](https://github.com/astubenbord/paperless-mobile) 的简体中文化版本。

上游目前**不含任何中文语言包**（只有 ar/ca/cs/de/en/es/fr/it/nl/pl/pt/ro/ru/sl/tr），本仓库补上了完整的 `lib/l10n/intl_zh.arb`：

- 覆盖 `intl_en.arb` 全部 535 条界面字符串，含复数、下拉选择等 ICU 消息；
- 术语约定：Correspondent → 对应人，Document Type → 文档类型，Storage Path → 存储路径，Archive Serial Number → 档案序列号，Inbox → 收件箱；
- 跟踪上游 `development` 分支（当前 5.0.0-alpha2），以保证与新版 paperless-ngx 服务端的 API 兼容。

## 安装

从 [Releases](../../releases) 下载 `app-arm64-v8a-release.apk`（绝大多数手机）。

> 包名保持 `de.astubenbord.paperless_mobile` 不变，但签名与官方不同，**安装前请先卸载官方版本**。之后可用 Obtainium 跟踪本仓库更新。

## 构建

CI 在推送 `zh-*` 标签时自动构建并发布 APK（`.github/workflows/zh-build.yml`）。

## 跟上上游

上游新增字符串后：

```bash
python3 tools/check_zh.py     # 列出缺失的 key
# 补进 lib/l10n/intl_zh.arb 后提交、打新的 zh-N 标签
```

## 许可

沿用上游 GPL-3.0。
