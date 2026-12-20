# PS5VR 简体中文汉化（Simplified Chinese Localization）

> 基于上游官方仓库 [johninnld/ps5vr](https://gitlab.com/johninnld/ps5vr)（`v1.4.13` / commit `a910eec`）维护的简体中文 (`zh-Hans`) 原地二进制补丁工具、**2,232 条已校验 UI/HTML 词库**、权威术语表及上游国际化提案。遵循上游 **GPL-3.0-or-later** 协议。

English summary: This lightweight localization repository distributes reproducible binary-patching tools (`apply_patch.py`, `fself_util.py`), a 2,232-entry verified `en → zh-Hans` dictionary, a 430-line glossary, and upstream proposal patches for [PS5VR v1.4.13](https://gitlab.com/johninnld/ps5vr). Pre-built releases are published under GitHub Releases.

---

## 快速下载与安装

前往 [**Releases**](https://github.com/jiangxingxiao/ps5vr-zh/releases)：

| 场景 | 下载哪个包 | 安装方式 |
|---|---|---|
| PS5 **已安装**官方 `v1.4.13` | `PS5VR汉化_v1.4.13_v3_补丁包.zip`（约 28 MB） | 解压后将 `eboot_zh.bin` 改名为 `eboot.bin` 覆盖至 `/data/homebrew/PPSA97350/eboot.bin`（同时覆盖 `sce_sys/param.json`） |
| PS5 **未安装**或仍是旧版 | `PS5VR汉化_v1.4.13_v3_完整安装包.zip`（约 262 MB） | 解压得到 `PPSA97350/` 覆盖至 `/data/homebrew/PPSA97350/` |

> **保留 `/data/ps5vr/` 目录**，已登录账号、片源与设置均不会丢失。

---

## 为什么采用原地二进制补丁方案？

1. **免编译、直接装 PS5**：无需搭建 PS5 SDK / LLVM 18 / Rust 环境。
2. **完整保留官方内置私有 API Key**：直接基于官方 `v1.4.13 eboot.bin` 修改 `.rodata`，不丢失任何官方在线能力。
3. **高安全标准**：100% 条目溯源至 `app/src/`，严格排除协议串、HTTP 状态短语、`flash_is_good()`、`Server returned*`、比较键及第三方静态库内部串，并按官方 `self_container.cpp` 精确重算 FSELF 容器 SHA-256 摘要（偏移 `0x510`）。

## 汉化覆盖与校验数据（v1.4.13-zh-v3）

- **总替换条目**：**2,232 条**（2,234 个 `.rodata` 槽位，总差异字节 `76,073 B`）
  - 头显 VR UI / OSD / 菜单 / 提示：**1,944 条**
  - `:8090` 手机 / 电脑网页 HTML：**288 条**
- **原版 `eboot.bin`**：`63,703,582 B`，SHA-256 `7a9210ff18c38fbc0d6d72ea1fe813a6adc3530e8914c54bec4219c59a8715a0`
- **汉化版 `eboot_zh.bin`**：`63,703,582 B`，SHA-256 `c95ed3f1cc04ac8982aaa7a7cda1f030625cd5a5dd48b73b8be18e8fa9091d20`
- **FSELF 容器摘要（`0x510`）**：
  - 原版：`167d2d58046a12a50dae04fa77554d9621d8feba370d18874ec840c2475b77aa`
  - v3：`6339f435a952af448f5bf2794f0be458af696054b81a451f6a090e358d95002f`

全部 7 道自动化验收门禁均已 **PASS**（差异边界 0 越界、100% 源码溯源、红线复扫 0 命中、printf/HTML/UTF-8/NUL 0 异常、术语检查 `Bass cut` → `低切`、FSELF 摘要复验匹配、字节级可复现）。

## 从官方原版自行复现

```bash
python3 l10n/zh-cn/apply_patch.py \
  --orig /path/to/official/v1.4.13/eboot.bin \
  --manifest l10n/zh-cn/patch_manifest.json \
  --out eboot_zh.bin
```

## 目录结构

- `l10n/zh-cn/apply_patch.py`：独立可复现二进制补丁器（含 FSELF 摘要重算）
- `l10n/zh-cn/fself_util.py`：FSELF 解析、稀疏 ELF 重建与摘要校验工具
- `l10n/zh-cn/patch_manifest.json`：2,232 条补丁清单
- `l10n/zh-cn/glossary.md`：430 行英→简中权威术语表
- `l10n/zh-cn/upstream-proposal/`：面向官方 GitLab 的纯净词库、参考补丁与英文 Issue 提案
  - `01-param-zh-hans.patch`
  - `02-cjk-font-priority-reference.patch`
  - `ps5vr-v1.4.13-en-zh-cn-dictionary.json`
  - `GITLAB_ISSUE_EN.md`
  - `提交指南_中文.md`
- `LICENSE` / `THIRD_PARTY_NOTICES.md`：遵循上游 GPLv3 协议与第三方声明

## 致谢与声明

- 感谢 [JohninNL / johninnld](https://gitlab.com/johninnld/ps5vr) 与 [theghostonline](https://github.com/theghostonline1/PS5VR) 开源并维护 PS5VR。
- 本仓库不包含任何私钥或未经授权的版权内容；仅供合法持有设备的用户学习与本地化交流使用。
