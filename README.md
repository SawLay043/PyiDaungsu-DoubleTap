# Pyidaungsu MM (Double Tap) for KeyMagic

A **Pyidaungsu MM** Myanmar Unicode keyboard layout family for **KeyMagic (v2 & v3)** where **unshifted keys double-tap to their `Shift` character**, while preserving all standard Pyidaungsu MM reordering, dotted-circle guards, and smart backspace rules.

## How It Works

- **Double-Tap for `Shift`:** Tap any unshifted key twice (e.g. `ww` $\rightarrow$ `ဝ`, `jj` $\rightarrow$ `ဲ`, `77` $\rightarrow$ `ရ`) instead of holding `Shift`.
- **Triple-Tap Revert:** Need a real doubled character like `တတိယ` or `၇၇`? Tap the key a 3rd time (`www` $\rightarrow$ `တတ`, `777` $\rightarrow$ `၇၇`).

---

## Variants

| Variant | File | Guide | Best For |
| --- | --- | --- | --- |
| **Smart *(Recommended)*** | [`Pyidaungsu_DoubleTap_Smart.km2`](Pyidaungsu_DoubleTap_Smart.km2) | [Smart Docs](docs/smart.md) | Full double-tap + Burmese smart auto-corrections (`၇` $\rightarrow$ `ရ`, `နျ` $\rightarrow$ `နှ`, `bbf` $\rightarrow$ `ဘယ်`, `;` $\rightarrow$ `ဂ`/`း`, `...`) |
| **Standard** | [`Pyidaungsu_DoubleTap.km2`](Pyidaungsu_DoubleTap.km2) | [Standard Docs](docs/standard.md) | Full double-tap on all keys with strict Pyidaungsu rules (`..` for ellipsis) |
| **Minimalist** | [`Pyidaungsu_DoubleTap_Minimalist.km2`](Pyidaungsu_DoubleTap_Minimalist.km2) | [Minimalist Docs](docs/minimalist.md) | Essential medials/vowels + `တတ` $\rightarrow$ `ဝ` only |

---

## How to Use

### KeyMagic v3
1. Download the `.km2` file you want from [Releases](../../releases) (recommended: `Pyidaungsu_DoubleTap_Smart.km2`).
2. Open **KeyMagic 3** $\rightarrow$ **Keyboards** $\rightarrow$ **Add / Import**.
3. Select the `.km2` file (or open the `.kms` file in **Create Keyboard** $\rightarrow$ **Convert & Import**).

### KeyMagic v2 (Windows)
> [!WARNING]
> KeyMagic v2 has engine limitations and may have compatibility issues—for example, typing `.` followed by `Shift+.` (`။`) may not produce `.။` properly. **KeyMagic v3** is recommended for the best experience.

1. Download the `.km2` file you want from [Releases](../../releases).
2. Open **KeyMagic** from the system tray and add/import the `.km2` file.
3. Switch your active layout to **Pyidaungsu MM (Double Tap Smart)** (or Standard / Minimalist).

---

## Project Files
- `Pyidaungsu_DoubleTap_Smart.kms` / `.km2` — Smart variant ([docs/smart.md](docs/smart.md)).
- `Pyidaungsu_DoubleTap.kms` / `.km2` — Standard variant ([docs/standard.md](docs/standard.md)).
- `Pyidaungsu_DoubleTap_Minimalist.kms` / `.km2` — Minimalist variant ([docs/minimalist.md](docs/minimalist.md)).
- `Pyidaungsu_DoubleTap.png` — Layout icon.
- `reference/` — Reference layouts (`Pyidaungsu MM.km2`, `ZawCode.kms`, and rule dump).
- `tools/dump_km2.py` — Helper script to inspect `.km2` binary rules.

---

## Credits & Acknowledgments

This project is a community-made double-tap extension built on top of the original Pyidaungsu Myanmar Unicode standard and KeyMagic ecosystem. Full credit goes to the original creators:

- **Pyidaungsu Myanmar Unicode Layout & Standard:** Created and maintained by the **Myanmar Computer Federation (MCF)** and the **Myanmar NLP Team / Myanmar NLP Research Center**.
- **KeyMagic & `Pyidaungsu MM` KeyMagic Layout:** Created by **Thant Thet Khin Zaw** ([@thantthet](https://github.com/thantthet)) — [KeyMagic](https://keymagic.net) ([`thantthet/keymagic-3`](https://github.com/thantthet/keymagic-3)) and [`thantthet/keymagic-keyboards`](https://github.com/thantthet/keymagic-keyboards), whose bundled `Pyidaungsu MM.km2` layout serves as the foundation for all variants in this repository.

---

I love creations, freedom, and helping out communities. I'm so broke and have lost a lot of hopes and dreams in my 20s. If this was useful somehow, please help me out by donating some leftover coins. Thank you!

**EVM address**
`0xB3E0f368Eb455f04F17C4bAac6D8a37886569Cf6`

**SOL address**
`CFHhH9DZEtMABn9ZxRwrSQ9cWmVmrCVpJNsHHQtsBm5U`
