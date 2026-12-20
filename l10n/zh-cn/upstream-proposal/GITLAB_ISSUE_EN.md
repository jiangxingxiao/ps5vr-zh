# Title

[Localization] Simplified Chinese (zh-Hans) support: 2,232-string dictionary, glossary & CJK font fallback proposal

# Body

Hi @johninnld,

Thank you for your incredible work on **PS5VR** (and thanks to @theghostonline for the original foundation)!

Because PS5VR currently embeds UI and `:8090` web strings directly in C/C++ without a runtime i18n layer, Chinese-speaking users have been maintaining localization via external binary patches. For **v1.4.13 (`a910eec`)**, I prepared a clean, verified Simplified Chinese (`zh-Hans`) localization package and would love to contribute it toward official multi-language support:

- **Repository & reproducible tools**: https://github.com/jiangxingxiao/ps5vr-zh
- **String dictionary (`ps5vr-v1.4.13-en-zh-cn-dictionary.json`)**: **2,232** source-grounded UI/HTML entries (`1,944` headset VR UI/OSD/menu strings + `288` `:8090` settings HTML strings). Protocol strings, HTTP status phrases, `flash_is_good()` comparisons, `Server returned*`, and third-party library strings are all excluded.
- **Terminology glossary (`glossary.md`)**: 430-line consistent English → Simplified Chinese glossary (e.g., `Bass cut` → `低切`, `Virtual Theater` → `虚拟影院`, `Virtual Cinema` → `虚拟影城`).

### Proposed low-risk upstream steps

1. **Add `zh-Hans` metadata in `app/sce_sys/param.json`** (zero risk, patch ready: `l10n/zh-cn/upstream-proposal/01-param-zh-hans.patch`):
   ```json
   "zh-Hans": {
     "titleName": "PS5VR"
   }
   ```
2. **Locale-aware CJK font fallback in `app/src/ui_text.c`** (reference patch: `l10n/zh-cn/upstream-proposal/02-cjk-font-priority-reference.patch`):
   PS5VR already loads `/preinst/common/font/DFHEI5-SONY.ttf` as `F_SYS_CN`, which is currently ordered after `F_SYS_JP` and `F_SYS_KR`.
   *Note:* Unconditionally moving `F_SYS_CN` ahead of `F_SYS_JP` would affect Japanese kanji glyph forms, so I recommend selecting the fallback order dynamically based on the active console/UI language (`zh-Hans` → `F_SYS_CN` first; otherwise keep `F_SYS_JP` first).
3. **Optional future i18n layer**:
   If you plan to introduce a lightweight string-table or JSON language-pack loader (e.g. loading `/app0/l10n/<lang>.json` or `/data/ps5vr/l10n/`), I would be happy to keep the Simplified Chinese (`zh-Hans`) translation up to date for future releases.

Please note that I do not have a local PS5 SDK / LLVM 18 build environment, so I intentionally did not submit an untested C++ i18n MR. Everything in the linked repository is released under **GPL-3.0-or-later**, matching upstream.

Thanks again for maintaining PS5VR!
