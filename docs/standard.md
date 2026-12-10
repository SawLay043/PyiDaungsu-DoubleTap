# Pyidaungsu MM (Double Tap — Standard)

**File:** [`Pyidaungsu_DoubleTap.km2`](../Pyidaungsu_DoubleTap.km2) · **Source:** [`Pyidaungsu_DoubleTap.kms`](../Pyidaungsu_DoubleTap.kms)

The **Standard** variant follows strict Pyidaungsu MM rules while letting every unshifted key double-tap to its `Shift` character.

---

## Double-Tap Key Reference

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

---

## Additional Behaviors

- **Triple-Tap Revert:** For consonants, numbers, and punctuation (`www` $\rightarrow$ `တတ`, `777` $\rightarrow$ `၇၇`, `...` $\rightarrow$ `..`), tapping a 3rd time reverts to two unshifted characters. Guarded by `DT_*` switches so typing `Shift+w` then `w` (`ဝတ`) does **not** trigger a revert.
- **Pre-Vowel `ေ` + Double-Tap:** Typing `ေ` (`a`) followed by a doubled key reorders properly (e.g. `aww` $\rightarrow$ `ဝေ`, `avss` $\rightarrow$ `လှေ`).
- **Full Pyidaungsu MM Compatibility:** Automatic `ါ`/`ာ` selection after `ခ ဂ င ဒ ပ ဝ`, standard medial/vowel reordering, Smart Backspace, and **KM2 v1.4** binary format.
