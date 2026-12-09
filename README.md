# Pyidaungsu MM (Double Tap) for KeyMagic

A **Pyidaungsu MM** Myanmar Unicode keyboard layout family for **KeyMagic (v2 & v3)** where **unshifted keys double-tap to their `Shift` character**, while preserving all standard Pyidaungsu MM reordering, dotted-circle guards, and smart backspace rules.

## Variants

| File | Description | Best For |
| --- | --- | --- |
| [`Pyidaungsu_DoubleTap_Smart.km2`](Pyidaungsu_DoubleTap_Smart.km2) | **Smart (Recommended)** — Full double-tap + Burmese smart auto-corrections + `...` $\rightarrow$ `...` | Everyday fast typing with fewer Shift keys and fewer typos |
| [`Pyidaungsu_DoubleTap.km2`](Pyidaungsu_DoubleTap.km2) | **Standard** — Full double-tap on all keys (`...` $\rightarrow$ `..`) | Strict Pyidaungsu MM rules with full double-tap |
| [`Pyidaungsu_DoubleTap_Minimalist.km2`](Pyidaungsu_DoubleTap_Minimalist.km2) | **Minimalist** — Essential double-taps only (`ြြ` $\rightarrow$ `ဲ`, `ျျ` $\rightarrow$ `ှ`, `ိိ` $\rightarrow$ `ီ`, `််` $\rightarrow$ `္`, `ါါ` $\rightarrow$ `ွ`, `့့` $\rightarrow$ `ံ`, `တတ` $\rightarrow$ `ဝ`) | Traditional Pyidaungsu typists who only want key medials/vowels on double-tap |

---

## Smart Variant Highlights (`Pyidaungsu_DoubleTap_Smart`)

In addition to all double-tap shortcuts, the **Smart** version automatically fixes common Myanmar typing mistakes that normally produce a dotted circle (`◌`) or require `Shift`:

- **Number-to-Letter Auto-Conversion (`၇` $\rightarrow$ `ရ`, `၀` $\rightarrow$ `ဝ`, `၈` $\rightarrow$ `ဂ`):**
  - **`ေ` + `၇` / `၀` / `၈` $\rightarrow$ `ရေ` / `ဝေ` / `ဂေ`:** Since `ေ` is never used before a Burmese digit, typing `a7muf` (`ေ` + `၇` + `ာ` + `က` + `်`) automatically produces **`ရောက်`** instead of `ေ၇◌ာက်`.
  - **`၇` / `၀` / `၈` + vowel, medial, or a-thet $\rightarrow$ `ရ` / `ဝ` / `ဂ`:** e.g. `7m` $\rightarrow$ `ရာ`, `0m` $\rightarrow$ `ဝါ`, `8m` $\rightarrow$ `ဂါ` (while `77` $\rightarrow$ `ရ` and `777` $\rightarrow$ `၇၇` still work).
- **Smart `ွ` (`g`) & `ဦ` (`m`):**
  - **`g` (`ါ`) after non-tall-aa consonants $\rightarrow$ `ွ`:** e.g. `ogm;` $\rightarrow$ **`သွား`**, `awg` $\rightarrow$ **`တွေ`** (since `ါ` is only used after `ခ ဂ င ဒ ပ ဝ`).
  - **`ါ` + single `m` $\rightarrow$ `ါဦ`:** e.g. `aeymm;` $\rightarrow$ **`နေပါဦး`** (saves one `m` tap).
  - **`်` / `ံ` / `း` + single `m` $\rightarrow$ `ဦ`:** e.g. `ကြည့်` + `m;` $\rightarrow$ **`ကြည့်ဦး`**, `သွား` + `m;` $\rightarrow$ **`သွားဦး`**.
  - **`j` (`ြ`) after non-`ြ` consonants $\rightarrow$ `ဲ`:** e.g. `ej` $\rightarrow$ **`နဲ`**, `tj` $\rightarrow$ **`အဲ`**, `vj` $\rightarrow$ **`လဲ`**, `7j` $\rightarrow$ **`ရဲ`**.
  - **`s` (`ျ`) after `ရ` / `ည` / `ဝ` / `ယ` $\rightarrow$ `ှ`:** e.g. `7s` $\rightarrow$ **`ရှ`**, `ns` $\rightarrow$ **`ညှ`**, `a7s` $\rightarrow$ **`ရှေ`** (`န` kept for `နျူကလီးယား`).
  - **`h` (`့`) after any consonant $\rightarrow$ `ံ`:** e.g. `uh` $\rightarrow$ **`ကံ`**, `ph` $\rightarrow$ **`စံ`**, `qh` $\rightarrow$ **`ဆံ`**, `th` $\rightarrow$ **`အံ`**, `thh` $\rightarrow$ **`အံ့`** (while `aph` $\rightarrow$ **`စေ့`**; type `်` before `့` for `့်`, e.g. `ujnfh` $\rightarrow$ **`ကြည့်`**).
- **Medial `ွ` After `ျ` / `ြ` (`ါ` $\rightarrow$ `ွ`):**
  - Since `ါ` (`g`) is never used after `ျ` or `ြ`, pressing `g` after `ျ`/`ြ` (including with `ေ`) automatically converts to `ွ`:
    - `aujg` $\rightarrow$ **`ကြွေ`**
    - `ujg` $\rightarrow$ **`ကြွ`**
    - `ausg` $\rightarrow$ **`ကျွေ`**
- **Common Orthography Auto-Corrections:**
  - `ဦ` $\rightarrow$ **`ဦ`** (`UD`)
  - `ဥ်` / `ဥာ` / `ဥ္` $\rightarrow$ **`ဉ်`** / **`ဉာ`** / **`ဉ္`** (`Uf`, `Um`)
  - `စျ` / `စေျ` $\rightarrow$ **`ဈ`** / **`ဈေ`** (`ps`, `aps`)
  - `သြ` $\rightarrow$ **`ဩ`** (`oj`), while `ojj` still gives **`သဲ`**
  - `၄င်း` $\rightarrow$ **`၎င်း`** (`4if;`)
- **Three-Dot Ellipsis:**
  - `..` $\rightarrow$ `။`, and a 3rd `.` turns `။` into `...` (three ASCII dots, not `…`).

---

## Double-Tap Key Reference (Smart & Standard)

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
| `-` | - | _ |
| `=` | = | + |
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

### Additional Behaviors
- **Triple-Tap Revert for Consonants, Numbers & Punctuation:** When you need a real doubled character (such as `တတိယ`, `ကက`, `၁၁`, `၇၇`), tap the key a **3rd time** to revert back (e.g. `www` $\rightarrow$ `တတ`, `777` $\rightarrow$ `၇၇`). Guarded by internal switches (`DT_*`) so typing `Shift+w` followed by `w` (`ဝတ`) does **not** trigger the revert.
- **Pre-Vowel `ေ` + Double-Tap:** Typing `ေ` (`a`) followed by a doubled key reorders properly (e.g. `aww` $\rightarrow$ `ဝေ`, `avss` $\rightarrow$ `လှေ`).
- **Full Pyidaungsu MM Compatibility:** Automatic `ါ`/`ာ` selection after `ခ ဂ င ဒ ပ ဝ`, standard medial/vowel reordering, Smart Backspace, and **KM2 v1.4** binary format for full compatibility with KeyMagic v2 and v3.

---

## How to Use

### KeyMagic v3
1. Open **KeyMagic 3** $\rightarrow$ **Keyboards** $\rightarrow$ **Add / Import**.
2. Select the `.km2` file (or open the `.kms` file in **Create Keyboard** $\rightarrow$ **Convert & Import**).

### KeyMagic v2 (Windows)
> [!WARNING]
> KeyMagic v2 has engine limitations and may have compatibility issues—for example, typing `.` followed by `Shift+.` (`။`) may not produce `.။` properly. **KeyMagic v3** is recommended for the best experience.

1. Download the `.km2` file you want from [Releases](../../releases) (recommended: `Pyidaungsu_DoubleTap_Smart.km2`).
2. Open **KeyMagic** from the system tray.
3. Add/import the `.km2` file.
4. Switch your active layout to **Pyidaungsu MM (Double Tap Smart)** (or Standard / Minimalist).

## Project Files
- `Pyidaungsu_DoubleTap_Smart.kms` / `Pyidaungsu_DoubleTap_Smart.km2` — Smart variant (KM2 v1.4).
- `Pyidaungsu_DoubleTap.kms` / `Pyidaungsu_DoubleTap.km2` — Standard variant (KM2 v1.4).
- `Pyidaungsu_DoubleTap_Minimalist.kms` / `Pyidaungsu_DoubleTap_Minimalist.km2` — Minimalist variant (KM2 v1.4).
- `Pyidaungsu_DoubleTap.png` — 16x16 layout icon.
- `reference/` — Reference layouts (`Pyidaungsu MM.km2`, `ZawCode.kms`, and rule dump).
- `tools/dump_km2.py` — Helper script to inspect `.km2` binary rules.

---

I love creations, freedom, and helping out communities. I'm so broke and have lost a lot of hopes and dreams in my 20s. If this was useful somehow, please help me out by donating some leftover coins. Thank you!

**EVM address**
`0xB3E0f368Eb455f04F17C4bAac6D8a37886569Cf6`

**SOL address**
`CFHhH9DZEtMABn9ZxRwrSQ9cWmVmrCVpJNsHHQtsBm5U`
