# Paperless Mobile 中文版

[Paperless Mobile](https://github.com/astubenbord/paperless-mobile) 的全量中文版，由 GitHub Actions 自动跟随上游 `development` 分支构建。

## 用法

到 [Releases](../../releases) 下载最新的 `paperless-mobile-zh-*.apk` 安装。

- 签名与官方版不同，**首次安装需先卸载官方版**（数据都在 Paperless 服务器上，不受影响）。
- 建议用 [Obtainium](https://github.com/ImranR98/Obtainium) 添加本仓库，自动收取更新。

## 这个仓库里有什么

| 文件 | 作用 |
|---|---|
| `intl_zh.arb` | 界面文案译文，对应上游 `lib/l10n/intl_zh.arb`（上游目前没有中文） |
| `zh_patch.py` | 补译写死在 Dart 代码里、ARB 覆盖不到的界面字符串 |
| `.github/workflows/zh-build.yml` | 拉上游 → 应用汉化 → 编译 → 发 Release |

上游一发新提交，流水线每天检查一次；上游 commit 没变就跳过，不会重复出包。

## 名词约定

`Correspondent` 译作「通信方」，`Document Type` 文档类型，`Storage Path` 存储路径，
`Inbox` 收件箱，`Archive Serial Number` 存档编号。

## 许可

应用本身版权归原作者 Anton Stubenbord，此后端仓库跟随上游的 GPL-3.0 许可。
