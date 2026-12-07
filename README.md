# Pyidaungsu MM (Double Tap) for KeyMagic

A **Pyidaungsu MM** Myanmar Unicode keyboard layout for **KeyMagic (v2 & v3)** where **every unshifted key double-taps to its `Shift` character**, while preserving all standard Pyidaungsu MM reordering, dotted-circle guards, and smart backspace rules.

## Features

1. **Double-Tap to Shift Character**
   Tap any unshifted key twice in a row to type its `Shift` counterpart without holding `Shift`:

   | Key | 1st Tap | 2nd Tap (Double-Tap) |
   | --- | --- | --- |
   | `` ` `` | ၐ | ဎ |
   | `1` | ၁ | ဍ |
   | `2` | ၂ | ၒ |
   | `3` | ၃ | ဋ |
   | `4` | ၄ | ၓ |
   | `5` | ၅ | ၔ |
   | `6` | ၆ | ၕ |
   | `7` | ၇ | ရ |
   | `8` | ၈ | * |
   | `9` | ၉ | ( |
   | `0` | ၀ | ) |
   | `q` | ဆ | ဈ |
   | `w` | တ | ဝ |
   | `e` | န | ဣ |
   | `r` | မ | ၎င်း |
   | `t` | အ | ဤ |
   | `y` | ပ | ၌ |
   | `u` | က | ဥ |
   | `i` | င | ၍ |
   | `o` | သ | ဿ |
   | `p` | စ | ဏ |
   | `[` | ဟ | ဧ |
   | `]` | ဩ | ဪ |
   | `\` | ၏ | ၑ |
   | `a` | ေ | ဗ |
   | `s` | ျ | ှ |
   | `d` | ိ | ီ |
   | `f` | ် | ္ |
   | `g` | ါ | ွ |
   | `h` | ့ | ံ |
   | `j` | ြ | ဲ |
   | `k` | ု | ဒ |
   | `l` | ူ | ဓ |
   | `;` | း | ဂ |
   | `z` | ဖ | ဇ |
   | `x` | ထ | ဌ |
   | `c` | ခ | ဃ |
   | `v` | လ | ဠ |
   | `b` | ဘ | ယ |
   | `n` | ည | ဉ |
   | `m` | ာ / ါ | ဦ |
   | `,` | , | ၊ |
   | `.` | . | ။ |
   | `/` | / | ? |
   | `-` | - | _ |
   | `=` | = | + |

2. **Triple-Tap Revert for Consonants & Numbers**
   When you need a real doubled consonant or number (such as `တတိယ`, `ကက`, `၁၁`, `၇၇`), tap the key a **3rd time** to revert back (e.g. `www` $\rightarrow$ `တတ`, `777` $\rightarrow$ `၇၇`).
   - Guarded by internal switches (`DT_*`) so typing `Shift+w` followed by `w` (`ဝတ`) or `Shift+7` followed by `7` (`ရ၇`) does **not** trigger the revert.

3. **Pre-Vowel `ေ` + Double-Tap**
   Typing `ေ` (`a`) followed by a doubled key reorders properly (e.g. `aww` $\rightarrow$ `ဝေ`, `a77` $\rightarrow$ `ရေ`).

4. **Full Pyidaungsu MM Compatibility**
   - Automatic `ါ` / `ာ` selection after `ခ ဂ င ဒ ပ ဝ`.
   - Standard medial and vowel reordering (`ျ ြ ွ ှ`, `ိ ီ ု ူ ဲ ံ ့ း`).
   - Dotted-circle (`◌`) guards and Smart Backspace rules.
   - Compiled in **KM2 v1.4** format for full compatibility with **KeyMagic v2** (as well as KeyMagic v3).

## How to Use

### KeyMagic v2 (Windows)
1. Download or locate [`Pyidaungsu_DoubleTap.km2`](Pyidaungsu_DoubleTap.km2).
2. Open **KeyMagic** from the system tray.
3. Add/import `Pyidaungsu_DoubleTap.km2`.
4. Switch your active layout to **Pyidaungsu MM (Double Tap)**.

### KeyMagic v3 (untested)
1. Open **KeyMagic 3** $\rightarrow$ **Keyboards** $\rightarrow$ **Add / Import**.
2. Select `Pyidaungsu_DoubleTap.km2` (or open `Pyidaungsu_DoubleTap.kms` in **Create Keyboard** $\rightarrow$ **Convert & Import**).

## Project Files
- `Pyidaungsu_DoubleTap.kms` / `Pyidaungsu_DoubleTap.km2` — Standard layout (KM2 v1.4, `...` $\rightarrow$ `..`).
- `Pyidaungsu_DoubleTap_Smart.kms` / `Pyidaungsu_DoubleTap_Smart.km2` — Smart variant (KM2 v1.4, `...` $\rightarrow$ `...` three ASCII dots, plus smart auto-corrections: `ေ`+`၇`/`၀`/`၈` $\rightarrow$ `ရေ`/`ဝေ`/`ဂေ`, `၇`/`၀`/`၈` + vowel/medial/a-thet $\rightarrow$ `ရ`/`ဝ`/`ဂ`, `ါ` (`g`) after `ျ`/`ြ` $\rightarrow$ `ွ` for `ကြွေ`/`ကျွေး`, `ဦ` $\rightarrow$ `ဦ`, `ဥ်`/`ဥာ` $\rightarrow$ `ဉ်`/`ဉာ`, `စျ` $\rightarrow$ `ဈ`, `သြ` $\rightarrow$ `ဩ`, `၄င်း` $\rightarrow$ `၎င်း`).
- `Pyidaungsu_DoubleTap_Minimalist.kms` / `Pyidaungsu_DoubleTap_Minimalist.km2` — Minimalist variant (KM2 v1.4, essential double-taps only: `ြြ` $\rightarrow$ `ဲ`, `ျျ` $\rightarrow$ `ှ`, `ိိ` $\rightarrow$ `ီ`, `််` $\rightarrow$ `္`, `ါါ` $\rightarrow$ `ွ`, `့့` $\rightarrow$ `ံ`, and `တတ` $\rightarrow$ `ဝ`).
- `Pyidaungsu_DoubleTap.png` — 16x16 layout icon.
- `reference/` — Reference layouts (`Pyidaungsu MM.km2`, `ZawCode.kms`, and rule dump).
- `tools/dump_km2.py` — Helper script to inspect `.km2` binary rules.
