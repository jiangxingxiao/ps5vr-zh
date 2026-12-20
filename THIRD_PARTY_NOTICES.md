# Third-party notices

PS5VR is Copyright (C) 2026 theghostonline and is distributed under the GNU General
Public License v3.0 or later. It builds on, links or bundles the following
components, each under its own license.

## Source in this repository

| Component | Where | License |
| --- | --- | --- |
| [Debrid Manager for PS5](https://gitlab.com/johninnld/debrid-manager-ps5) revision `948548d`, title package checks, staging, rollback and SHA-256 | `helper/update_package.h`, `helper/ps5vr-update.c`, `helper/update_sha256.c` | [MIT](helper/DEBRID-MANAGER-LICENSE.txt), Copyright (c) 2026 JohninNL and the Debrid Manager contributors |
| QuickJS-NG JavaScript engine | `app/third_party/quickjs/` | [MIT](app/third_party/quickjs/LICENSE) |
| YouTube player scripts, Meriyah and astring | `app/assets/youtube/` | [Notices and licences](app/assets/youtube/NOTICE.txt) |
| Playback badge lettering, Poppins Bold outlines | `app/src/playback_badge_art.inc` | [SIL Open Font License 1.1](app/third_party/playback_badges/Poppins-OFL.txt) |
| [WebXR Input Profiles generic hands](https://github.com/immersive-web/webxr-input-profiles/tree/f4992299601614adbfefd398dc8e281556bb7444/packages/assets/profiles/generic-hand), modified rig, weights and materials | `design/vr-input/` | MIT, Copyright (c) 2019 Amazon. See `design/vr-input/LICENSE-assets.md`. |
| PS5 media engine and native-app packaging toolkit, from an open-source GPL-3.0 PS5 media player (itself a fork of ProsperoPlayer); modified for this project in 2026 | `app/engine/`, `app/tools/native-app/`, `app/scripts/` | GPL-3.0-or-later (`app/engine/LICENSE.ENGINE`) |
| Player interface and session code from an open-source GPL-3.0 PS5 media app, modified | `app/src/` | GPL-3.0-or-later |
| LibreELEC-CB1 `fc229c30ed` CM v4 target resolution and independent numerical reference (`CB1/src/dvbridge_creative.c`) | `app/src/hdr_cm4.c`, `app/tools/shaders/cm4.py` | GPL-2.0-or-later |
| [libplacebo](https://code.videolan.org/videolan/libplacebo) `4509580f` IPT colour transforms and matrix constants, numerical reference only | `app/tools/shaders/cm4.py` | LGPL-2.1-or-later |
| LibreELEC-CB1, revision `fc229c30ed`, Dolby Vision enhancement-layer splitter and picture-order pairing, adapted for PS5VR's secondary FFmpeg decoder, and reconstruction filter reference | `app/third_party/cb1/`, `app/tools/shaders/gen_fel_video_pipes.py` | GPL-2.0-or-later |
| edge264 (H.264 / MVC decoder) | `app/third_party/edge264/` | BSD-3-Clause |
| NanoSVG | `app/third_party/nanosvg/` | zlib |
| cJSON | `app/engine/addons/src/cJSON.c` | MIT |
| nlohmann/json 3.11.3, Copyright (c) Niels Lohmann | `app/third_party/nlohmann/json.hpp` | MIT |
| Wuplay core (HTTP, configuration, session, library, progress, add-ons), vendored from an open-source GPL-3.0 PS5 Wuplay client | `app/src/wuplay/` | GPL-3.0-or-later |
| NuvioTV colour wordmark, from NuvioMedia/NuvioTV `assets/brand/app_logo_wordmark.png` (used for the Nuvio source); saved-library wire fields follow its `SupabaseLibrarySyncRemoteDataSource.kt` | `app/assets/nuvio_logo_wordmark.png`, `app/src/vr_nuvio_library.h` | GPL-3.0 (NuvioTV `LICENSE`); Nuvio branding belongs to its owners |
| QR Code generator library, Copyright (c) Project Nayuki | `app/src/qrcodegen.c`, `qrcodegen.h` | MIT |
| FSR 1 (EASU, RCAS), GLSL port | `app/engine/shaders/agc/` | MIT (AMD) |
| AMD FidelityFX FSR 1.0.2 shader headers, Copyright (c) 2021 Advanced Micro Devices, Inc.; vendored unchanged (commit `a21ffb8f`), inlined into the passthrough camera shaders | `app/third_party/fidelityfx-fsr1/` (`license.txt`), `app/engine/shaders/agc/vr_camera_*` | MIT (AMD) |
| Anime4K CNN weights | `app/engine/shaders/agc/` | MIT (bloc97) |
| AGC pipeline builder and the LLPC gfx1013 patch, from EVO-PLAYER-PS5 (https://github.com/sainsaji/EVO-PLAYER-PS5); build tooling, not in the app | `app/tools/shaders/build_agc_pipes.py`, `app/tools/shaders/patches/llpc-add-gfx1013.py` | GPL-3.0 |
| Inter typeface | `app/assets/fonts/` | SIL Open Font License 1.1 |
| Roboto typeface | `app/assets/fonts/` | Apache-2.0 |
| Noto Naskh Arabic, Noto Emoji | `app/assets/fonts/` | SIL Open Font License 1.1 |
| Player icons; Material Design icons | `app/assets/icons/` | GPL-3.0; Apache-2.0 |
| Harletty Bridge [dca and auro](https://github.com/harletty/harletty-bridge/tree/572446d0c20b0baea96b9f4a4cc72ae298d9d1cd), adapted for the spatial audio decoders | [Source, modifications and dependency pins](app/third_party/harletty_ps5/README.md) | [dca LGPL-2.1-or-later](app/third_party/harletty_ps5/vendor/dca/LICENSE), [NOTICE](app/third_party/harletty_ps5/vendor/dca/NOTICE), [auro GPL-3.0-or-later](app/third_party/harletty_ps5/vendor/auro/LICENSE) |
| Rust dependencies for the Harletty adapters | [Locked versions](app/third_party/harletty_ps5/Cargo.lock) | libm (MIT), log and thiserror (MIT or Apache-2.0) |
| harletty-bridge `eac3` crate (https://github.com/harletty/harletty-bridge), by Rainbaby: the E-AC-3 Joint Object Coding decoder, EMDF container, QMF bank and object audio metadata parser, ported to C | `app/engine/media/src/eng_joc*.c`, `eng_oamd.c` | Apache-2.0 |
| `truehd` crate (Dolby TrueHD / MLP decoder, harletty's fork https://github.com/harletty/truehdd of truehdd), by Rainbaby, ported to C; `oamd` crate (https://github.com/harletty/oamd) for how differential object positions resolve | `app/engine/media/src/eng_truehd*.c`, `eng_oamd.c` | Apache-2.0 |
| SADIE II head-related impulse responses (subjects D1 Neumann KU100, H7, H11, H15, H18, H20), Copyright 2018 University of York; reduced to a table for the headset's surround audio | `app/engine/media/src/eng_vr_hrtf_data.h` (`SADIE-II-NOTICE.txt`) | Apache-2.0 |
| HearBridge-PS5 HCI USB transport (ugen slot/ring plumbing, endpoint discovery, chip bring-up), Realtek patch uploader (btrtl-style container parsing, chip table, 0xFC20 fragments; itself following Linux's `drivers/bluetooth/btrtl.c`, GPL-2.0-or-later) and A2DP source (SBC encoder written from the A2DP specification; L2CAP channel handling, SDP client data-element walk and SDP server records, AVDTP signalling, capability parsing, SBC configuration and acceptor answers, RTP media packets, the SSP Just Works pairing sequence, ACL credit pacing and the `paired.ini` bond format) and LDAC support (the LDAC capability octets and 48 kHz choice, the 13-step bitrate ladder, the libldac adapter and its MTU budget, the ideas of the LDAC adaptive-bitrate controller and of Auto latency), Copyright X-F1REBALL-X; AVRCP absolute volume (`avrcp.c`, unchanged but for the logger, and its SDP records), adapted for the `ps5vr-ble` payload (external adapters only; share mode, BD_ADDR cloning, SMP, system audio capture, HFP, quality presets and the web UI not taken; the A2DP code restated as an event-driven state machine, the endpoint choice made over every endpoint, the LDAC bitrate always adaptive from the top step, dual-channel LDAC accepted, Auto latency restated per codec) | `ble/hci_usb.c`, `ble/hci_cmd.c`, `ble/hci.h`, `ble/usb_hci_desc.c`, `ble/realtek_fw.c`, `ble/realtek_fw.h`, `ble/sbc_enc.c`, `ble/sbc_enc.h`, `ble/avdtp.c`, `ble/avdtp.h`, `ble/a2dp_sdp.c`, `ble/a2dp_sdp.h`, `ble/l2cap.c`, `ble/l2cap.h`, `ble/bt_audio.c`, `ble/bt_audio.h`, `ble/bt_paired.c`, `ble/bt_paired.h`, `ble/ldac_enc.c`, `ble/ldac_enc.h`, `ble/bt_tune.c`, `ble/bt_tune.h`, `ble/avrcp.c`, `ble/avrcp.h`, `app/tests/test_realtek_fw.c`, `app/tests/test_bt_audio.c`, `app/tests/test_bt_audio_link.c`, `app/tests/test_bt_ldac.c` | GPL-3.0-or-later |
| HearBridge-PS5 equalizer and night mode (`eq.c`: the 5-band RBJ biquads and the five presets; `night.c`: the compressor), Copyright X-F1REBALL-X; unchanged but for the includes, plus a float night-mode process, for PS5VR's Sound presets and Night mode | `app/engine/media/src/hb_eq.c`, `app/engine/media/include/hb_eq.h`, `app/engine/media/src/hb_night.c`, `app/engine/media/include/hb_night.h`, `app/engine/media/src/eng_sound.c` | GPL-3.0-or-later |
| HearBridge-PS5 1.6 aptX family and LHDC v5 support (`aptx.c`: the aptX / aptX HD / aptX LL capability elements, 48 kHz stereo choice and rates; `aptx_enc.c`: the libfreeaptx adapter; `lhdc.c`: the LHDC v5 capability element, configuration and encoder wrapper; the media packet layouts and Auto's codec order; 1.6.2's LHDC adaptive bitrate, restated as `lhdc_abr.c`; the codec tests), Copyright X-F1REBALL-X, with its codec ids mapped onto ours and the starved-credits signal added | `ble/aptx.c`, `ble/aptx.h`, `ble/aptx_enc.c`, `ble/aptx_enc.h`, `ble/lhdc.c`, `ble/lhdc.h`, `ble/lhdc_abr.c`, `ble/lhdc_abr.h`, `app/tests/test_bt_codecs.c` | GPL-3.0-or-later |
| FFmpeg 9.1 `libavcodec` (its native AAC encoder alone) and `libavutil`, Copyright the FFmpeg developers; built for `ps5vr-ble` by `app/scripts/build-ffmpeg-aac-ps5.sh` (LGPL configuration, nothing else enabled) and linked statically into it; the app's own FFmpeg is listed separately | `ps5vr-ble.elf` (built from FFmpeg n9.1 source, https://ffmpeg.org) | LGPL-2.1-or-later |
| libfreeaptx (aptX and aptX HD encoder, derived from FFmpeg's), Copyright Pali Rohár and contributors; vendored unchanged from HearBridge-PS5 (`README.hearbridge.md`) | `ble/third_party/libfreeaptx/` (`COPYING`) | LGPL-2.1-or-later |
| LHDC v5 encoder, AOSP `system/audio/codecs/lhdcv5` (android-17.0.0_r1), as the portable C port HearBridge-PS5 vendors (bit-exact with AOSP's; its only change: libm-free sin/cos/floor), Copyright The Android Open Source Project and Savitech | `ble/third_party/lhdcv5/` (`LICENSE`, `NOTICE`, `README.hearbridge.md`) | Apache-2.0 |
| libldac (LDAC encoder), Copyright 2013 - 2016 Sony Corporation; AOSP `platform/external/libldac`, vendored from HearBridge-PS5 with its two-line patch that opens all 13 bitrate steps to `ldacBT_set_eqmid` (`README.hearbridge.md`). Its NOTICE: "Taking the certification process is required to use LDAC in your products. For the detail of certification process, see https://www.sony.net/Products/LDAC/aosp/" | `ble/third_party/libldac/` (`LICENSE`, `NOTICE`) | Apache-2.0 |
| Realtek RTL8761BU Bluetooth firmware and config (`rtl_bt/rtl8761bu_fw.bin`, `rtl8761bu_config.bin` from linux-firmware), Copyright Realtek Semiconductor Corporation; embedded unmodified as byte arrays (taken from HearBridge-PS5's `src/rtl_fw_blobs.h`) and uploaded to RTL8761BU sticks such as the ASUS USB-BT500 | `ble/rtl_fw_blobs.h` (`ble/LICENCE.rtlwifi_firmware.txt`) | Redistributable, linux-firmware licence (binary only, no reverse engineering) |

## Linked libraries (from the PS5 SDK sysroot)

| Component | License |
| --- | --- |
| libopus (IAMF Opus decoder) | BSD-3-Clause |
| libarchive (PS5VR update ZIP reader) | BSD-2-Clause and bundled component licences |
| FFmpeg n9.1 (libavformat, libavcodec, libavutil, libswresample, libswscale) | LGPL-2.1+ / GPL as configured |
| dav1d | BSD-2-Clause |
| libass | ISC |
| FreeType | FreeType License |
| HarfBuzz | MIT |
| FriBidi | LGPL-2.1+ |
| Fontconfig, Expat | MIT |
| libpng | libpng License |
| libjpeg-turbo | IJG / BSD-3-Clause |
| libwebp | BSD-3-Clause |
| libxml2 | MIT |
| libsmb2, libnfs | LGPL-2.1+ |
| libssh2 | BSD-3-Clause |
| curl | curl License (MIT-style) |
| libpsl | MIT |
| OpenSSL | Apache-2.0 |
| zlib, bzip2, xz, zstd | zlib / bzip2 / 0BSD / BSD |

PlayStation, PS5 and PS VR2 are trademarks of Sony Interactive Entertainment.
This project is not affiliated with Sony.
