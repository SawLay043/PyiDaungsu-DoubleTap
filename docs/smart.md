# Pyidaungsu MM (Double Tap Smart)

**File:** [`Pyidaungsu_DoubleTap_Smart.km2`](../Pyidaungsu_DoubleTap_Smart.km2) · **Source:** [`Pyidaungsu_DoubleTap_Smart.kms`](../Pyidaungsu_DoubleTap_Smart.kms)

The **Smart (Recommended)** variant is built with one goal in mind: **eliminating `Shift` usage as much as possible—or completely**—so you can type smoothly in a single unshifted flow without stopping to think about holding `Shift` or double-tapping.

It includes every double-tap shortcut from [Standard](standard.md), plus context-aware Burmese rules that automatically turn single-tap keys (like `g` $\rightarrow$ `ွ`, `j` $\rightarrow$ `ဲ`, `s` $\rightarrow$ `ှ`, `h` $\rightarrow$ `ံ`, `၇` $\rightarrow$ `ရ`, `;` $\rightarrow$ `ဂ`) into the right character based on what you're typing.

---

## Smart Auto-Corrections

### 1. Number-to-Letter Auto-Conversion (`၇` $\rightarrow$ `ရ`, `၀` $\rightarrow$ `ဝ`, `၈` $\rightarrow$ `ဂ`)
- **`ေ` + `၇` / `၀` / `၈` $\rightarrow$ `ရေ` / `ဝေ` / `ဂေ`:** Since `ေ` is never used before a Burmese digit, typing `a7muf` (`ေ` + `၇` + `ာ` + `က` + `်`) produces **`ရောက်`**. Habitual double-taps (`a77`, `a00`, `a88`) are absorbed cleanly.
- **`၇` / `၀` / `၈` + vowel, medial, or a-thet $\rightarrow$ `ရ` / `ဝ` / `ဂ`:**
  - `7m` $\rightarrow$ `ရာ`, `0m` $\rightarrow$ `ဝါ`, `8m` $\rightarrow$ `ဂါ`
  - `7g` $\rightarrow$ **`ရွ`** (`7gg` stays `ရွ`, while `777` reverts to `၇၇`)
  - `7s` $\rightarrow$ `ရှ`, `0s` $\rightarrow$ `ဝှ`
  - `7 + i + f` (`၇င်`) $\rightarrow$ **`ရင်`**
  - `7 + 7 + i + f` (`၇၇` flow) $\rightarrow$ **`ရရင်`** *(while `Shift+7` + `i + f` stays `ရင်`)*
  - `7` + consonant + `်` $\rightarrow$ `ရ...်` (e.g. `ရက်`, `ရန်`, `ရပ်`)
- **`၇` + common verb endings $\rightarrow$ `ရ...`** *(leaves counters like `၇ခု`, `၇လ`, `၇နှစ်`, `၇ပတ်`, `၇တန်း`, `၇မိုင်` untouched)*:
  - `၇ပါ` (`7yg` / `7ym`) $\rightarrow$ **`ရပါ`**
  - `၇တာ` (`7wm`) $\rightarrow$ **`ရတာ`**
  - `၇တယ်` (`7wBf`) $\rightarrow$ **`ရတယ်`**
  - `၇တော့` (`7awgh`) $\rightarrow$ **`ရတော့`**
  - `၇မယ်` (`7rBf`) $\rightarrow$ **`ရမယ်`**
  - `၇မလာ` (`7rvm`) $\rightarrow$ **`ရမလာ`** (`ရမလား`)
  - `၇မှာ` (`7rssm`) $\rightarrow$ **`ရမှာ`**
  - `၇လာ` (`7vm`) $\rightarrow$ **`ရလာ`** (`ရလား`)
  - `၇လို` (`7vdk`) $\rightarrow$ **`ရလို`** (`ရလို့`)
  - `၇ပြီ` (`7yjD`) $\rightarrow$ **`ရပြီ`** (`ရပြီး`)
  - `၇ဘူ` (`7bl`) $\rightarrow$ **`ရဘူ`** (`ရဘူး`)

### 2. Smart `ွ` (`g`), `ဲ` (`j`), `ှ` (`s`), `ံ` (`h`), & `ဦ` (`m`)
- **`g` (`ါ`) after non-tall-aa consonants $\rightarrow$ `ွ`:** e.g. `ogm;` $\rightarrow$ **`သွား`**, `awg` $\rightarrow$ **`တွေ`** (since `ါ` is only used after `ခ ဂ င ဒ ပ ဝ`). Habitual `gg` after `ွ`/`ွေ` and stray `g` after `ော` (`သော` + `g`) are absorbed so you don't get `တွေါ`, `နွေါ`, `သွေါ`, or `သောါ`.
- **`g` (`ါ`) after `ျ` / `ြ` / `ှ` $\rightarrow$ `ွ`:** e.g. `aujg` $\rightarrow$ **`ကြွေ`**, `ujg` $\rightarrow$ **`ကြွ`**, `ausg` $\rightarrow$ **`ကျွေ`**, `မွှေး`, `နွှဲ`, `လွှာ`, `ရွှေ`.
- **`မ` / `လ` / `န` + `ွ` + `s` (or `ျ` + `g`) $\rightarrow$ `ွှ`:** Typing `ွ` before `s` (`rgs` / `args`) or `s` before `g` (`rsg` / `arsg`) both produce **`မွှ`** / **`မွှေ`** (and **`လွှ`**, **`နွှ`**).
- **`j` (`ြ`) after non-`ြ` consonants $\rightarrow$ `ဲ`:** e.g. `ej` $\rightarrow$ **`နဲ`**, `tj` $\rightarrow$ **`အဲ`**, `vj` $\rightarrow$ **`လဲ`**, `7j` $\rightarrow$ **`ရဲ`**.
- **`s` (`ျ`) after `င` / `ည` / `ယ` / `ရ` / `ဝ` or `ြ` $\rightarrow$ `ှ`:** e.g. `7s` $\rightarrow$ **`ရှ`**, `ns` $\rightarrow$ **`ညှ`**, `is` $\rightarrow$ **`ငှ`**, `a7s` $\rightarrow$ **`ရှေ`**, `rjsm;` $\rightarrow$ **`မြှား`**.
- **Context-aware `နျ` $\rightarrow$ `နှ`:** `န` + `s` stays `နျ` before `ူ` (`l`) so **`နျူးကလီးယား`** works, and automatically converts to **`နှ`** with `ေ` (`နှေ`), `g`/`G` (`နွှ`), vowels/tones (`နှာ`, `နှုတ်`, `နှိပ်`, `နှဲ`, `နှံ`), or following consonants (`နှင်`, `နှစ်`, `နှက်`).
- **`h` (`့`) after consonants & medials $\rightarrow$ `ံ` (and `ြ + h` $\rightarrow$ `ဲ့`):** e.g. `uh` $\rightarrow$ **`ကံ`**, `ph` $\rightarrow$ **`စံ`**, `thh` $\rightarrow$ **`အံ့`**, `ysh` $\rightarrow$ **`ပျံ`**, `egh` $\rightarrow$ **`နွံ`**, `7ghh` $\rightarrow$ **`ရွံ့`**, `vssh` $\rightarrow$ **`လှံ`** (while `aph` $\rightarrow$ **`စေ့`** and `aujh` $\rightarrow$ **`ကြေ့`**; type `်` before `့` for `့်`, e.g. `ujnfh` $\rightarrow$ **`ကြည့်`**). After `ြ`, single `h` produces **`ဲ့`** (`ujh` $\rightarrow$ **`ကဲ့`**, `wjh` $\rightarrow$ **`တဲ့`**, `rjh` $\rightarrow$ **`မဲ့`**), while a 2nd `h` reverts cleanly to **`ြံ`** (`ujhh` $\rightarrow$ **`ကြံ`**, `cjhh` $\rightarrow$ **`ခြံ`**, `ujhhh` $\rightarrow$ **`ကြံ့`**).
- **`ါ` + single `m` $\rightarrow$ `ါဦ`:** e.g. `aeymm;` $\rightarrow$ **`နေပါဦး`** (saves one `m` tap).
- **`်` / `ံ` / `း` + single `m` $\rightarrow$ `ဦ`:** e.g. `ကြည့်` + `m;` $\rightarrow$ **`ကြည့်ဦး`**, `သွား` + `m;` $\rightarrow$ **`သွားဦး`**.

### 3. `ဘယ်` / `...ယ်` & `;` (`း` vs `ဂ`) Shortcuts
- **`bbbf` (`ဘဘ်`) $\rightarrow$ `ဘယ်`**, **`wwf` (`ဝ်`) $\rightarrow$ `ဝတ်`** *(so `ဝတ်`, `အဝတ်`, `ဝတ္ထု` work in pure double-tap while `wwwf` stays `တတ်`)*, **`aaa` $\rightarrow$ `ဗေ`** *(so `ဗေဒင်`, `ဗေဒါ`, `ဗောဓိ`, `ဗောက်`, `ဗွေ` work in pure double-tap)*
- **Standalone `bbf` $\rightarrow$ `ဘယ်`:** When `bbf` is typed at the start of a word or after a finished syllable, it becomes **`ဘယ်`**; after a consonant, medial (`ျ`, `ြ`, `ွ`, `ှ`), or `ို` (`ကိုယ်`), it stays **`...ယ်`** (`မယ်`, `တယ်`, `ကြယ်`, `ကိုယ်`).
- **`Consonant / Medial / ို` + `b` + `f` (`တဘ်`, `ကဘ်`, `ကိုဘ်`) $\rightarrow$ `...ယ်`:** Types `တယ်`, `ကယ်`, `ကိုယ်` in one less tap (since `ဘ်` never follows a consonant/medial/`ို` in Burmese).
- **Smart `;` (`း` $\rightarrow$ `ဂ`):**
  - `;` alone still types **`း`** (`U1038`) so you can write or mention `း` normally, and `;;` double-taps to **`ဂ`**.
  - When followed by a vowel, medial, or consonant + `်`, `;` automatically converts to **`ဂ`**: `;dk` $\rightarrow$ **`ဂို`**, `;m` $\rightarrow$ **`ဂါ`**, `;s` $\rightarrow$ **`ဂျ`** (`ဂျာနယ်`, `ဂျုံ`), `;j` $\rightarrow$ **`ဂြ`** (`ဂြိုဟ်`), `;uf` $\rightarrow$ **`ဂက်`**.
  - **`ေ` + `;` $\rightarrow$ `ဂေ`** (`a;` $\rightarrow$ `ဂေဟာ`), and `;` after `ော`, `ေါ`, or `ေ့` turns into **`ဂ`** (`ရောဂါ`, no `ပေါး`/`ရေား`/`ကေ့း`).
  - **`ိ` + `;` $\rightarrow$ `ီး` & `ု` + `;` $\rightarrow$ `ူး`:** Since `ိး` and bare `ုး` don't exist in Burmese, `ကြိ` + `;` $\rightarrow$ **`ကြီး`**, `ကျိ` + `;` $\rightarrow$ **`ကျီး`**, `ဘု` + `;` $\rightarrow$ **`ဘူး`** (while `ို` + `;` stays **`ိုး`**, e.g. `ကိုး`).
- **Smart `k` (`ု` $\rightarrow$ `ဒ`) & `l` (`ူ` $\rightarrow$ `ဓ`):**
  - **`ေ` alone + `k` (`a + k`) $\rightarrow$ `ဒေ`** (`ဒေသ`), and **`...ေ` + `k` (`a + w + k`) $\rightarrow$ `တေဒ`** (`ဝေဒနာ`, `ဗေဒ`), with habitual `kk` absorbed.
  - **`ေ` alone + `l` (`a + l`) $\rightarrow$ `ဓေ`**, and **`...ေ` + `l` (`a + w + l`) $\rightarrow$ `တေဓ`** (`နိသေဓ`, `သုမေဓာ`), with habitual `ll` absorbed.
  - **Single-tap `k`/`l` + vowel/medial $\rightarrow$ `ဒ`/`ဓ`:** `k + m` $\rightarrow$ **`ဒါ`** (`ဒါပေမဲ့`, `ပဒါး`), `l + m` $\rightarrow$ **`ဓာ`** (`ဓာတ်`, `ပဓာန`, `အဘိဓာန်`), `k + d/D` $\rightarrow$ **`ဒိ`/`ဒီ`** (`နဒီ`, while `<Consonant> + k + d` stays **`ို`**, e.g. `ကို`), `l + d/D` $\rightarrow$ **`ဓိ`/`ဓီ`** (`အဓိက`, `သမာဓိ`), `k/l + j` $\rightarrow$ **`ဒြ`/`ဓြ`** (`ဒြပ်`, `jj` $\rightarrow$ `ဒဲ`/`ဓဲ`), and `k/l + g` $\rightarrow$ **`ဒါ`/`ဓွ`** (`kgg` $\rightarrow$ `ဒွ`). Pressing a 2nd `m` after a consonant safely reverts to `ဦ` (e.g. `လူဦးရေ`, `ခုဦး`), and `ို` (`ကိုဦး`, `ကိုဒ`) is guarded.
  - **Context-aware 3-tap `C + kkk` (`Cဒု` vs `Cုဒ`) & `C + lll` (`Cဓူ` vs `Cူဓ`):** Stays **`Cဒု`** before consonants (e.g. **`ပဒုမ္မာ`** via `ykkkrffrm`), and automatically pivots to **`Cုဒ`** when followed by `်`/`္` (`ပုဒ်`, `ဗုဒ္ဓ`, `သုဒ္ဓ`, `သမုဒ္ဒရာ`, `မုဒ်`, `ကုဒ်`), `ိ`/`ီ` (`မုဒိတာ`, `မုဒိမ်း`), a 4th `k` (`မုဒုံ`), `ြ`/`ဲ` (`မုဒြာ`), or other vowels/medials (while `ပဒို` typed as `ykkdk` stays `ပဒို`). Symmetrically resolves `C + lll` (`Cဓူ` vs `Cူဓ`).

### 4. Orthography & Punctuation
- `ဥ` + `ီ` (`UD`) or `ဥ` + `ိိ` (`Udd`) $\rightarrow$ **`ဦ`**
- `ဥ်` / `ဥာ` / `ဥ္` $\rightarrow$ **`ဉ်`** / **`ဉာ`** / **`ဉ္`** (`Uf`, `Um`)
- `စျ` / `စေျ` $\rightarrow$ **`ဈ`** / **`ဈေ`** (`ps`, `aps`)
- `သြ` $\rightarrow$ **`ဩ`** (`oj`), while `ojj` still gives **`သဲ`**
- `ေဩာ်` $\rightarrow$ **`ဪ`**
- `၄င်း` $\rightarrow$ **`၎င်း`** (`4if;`)
- **Stacked-consonant & spelling auto-corrections (no `္` needed):**
  - `ဒုခ` / `ဒုကခ` / `ဒုက်ခ` $\rightarrow$ **`ဒုက္ခ`** *(while `လိုချင်`, `သုခ`, `မုခ်`, `အခုကခက်တယ်` stay intact)*, `ပဋိပကခ` $\rightarrow$ **`ပဋိပက္ခ`**
  - `ပြသနာ` / `ပြသာနာ` $\rightarrow$ **`ပြဿနာ`**, `ပစစည်း` / `ပစ်စည်း` $\rightarrow$ **`ပစ္စည်း`**, `တိရစဆာန်` / `တိရစ်ဆာန်` $\rightarrow$ **`တိရစ္ဆာန်`**
  - `မနတလေး` / `မန်တလေး` $\rightarrow$ **`မန္တလေး`**, `သတတဝါ` / `သတ်တဝါ` $\rightarrow$ **`သတ္တဝါ`**, `မိတတူ` / `မိတ်တူ` $\rightarrow$ **`မိတ္တူ`**
  - `ကုမ်ပဏီ` / `ကုန်ပဏီ` / `ကုမပဏီ` / `ကုမ်ပနီ` / `ကုန်ပနီ` $\rightarrow$ **`ကုမ္ပဏီ`**, `တက်ကသိုလ်` $\rightarrow$ **`တက္ကသိုလ်`**, `ပုဂ်ဂလိက` / `ပုက်ဂလိက` $\rightarrow$ **`ပုဂ္ဂလိက`**, `အဓိပ်ပါယ်` $\rightarrow$ **`အဓိပ္ပာယ်`**, `သက်ကရာဇ်` $\rightarrow$ **`သက္ကရာဇ်`**, `ကမ်ဘာ` $\rightarrow$ **`ကမ္ဘာ`**, `သမ်မတ` $\rightarrow$ **`သမ္မတ`**, `မေတ်တာ` $\rightarrow$ **`မေတ္တာ`**, `ဝတ်ထု` $\rightarrow$ **`ဝတ္ထု`**, `သိပ်ပံ` $\rightarrow$ **`သိပ္ပံ`**, `စက်ကူ` $\rightarrow$ **`စက္ကူ`**, `စက်ကန့်` $\rightarrow$ **`စက္ကန့်`**, `စတုတ်ထ` $\rightarrow$ **`စတုတ္ထ`**, `အတ်တ` $\rightarrow$ **`အတ္တ`**, `သမုဒ်ဒရာ` $\rightarrow$ **`သမုဒ္ဒရာ`**, `သင်ချိုင်း` $\rightarrow$ **`သင်္ချိုင်း`**, `မိတ်ထီလာ` $\rightarrow$ **`မိတ္ထီလာ`**
  - `သုဒသန` / `သဒုသန` / `သဒုဿန` $\rightarrow$ **`သုဒဿန`**, `ဒသန` $\rightarrow$ **`ဒဿန`** *(while `ဒသမ` stays intact)*, `ဝိပသနာ` $\rightarrow$ **`ဝိပဿနာ`**, `အဓိဌာန်` $\rightarrow$ **`အဓိဋ္ဌာန်`**, `ပြဌာန်း` $\rightarrow$ **`ပြဋ္ဌာန်း`**, `ပဌာန်း` $\rightarrow$ **`ပဋ္ဌာန်း`**, `ဥက်ကဌ` / `ကက်ကဌ` / `ကက္က` (`uuuffu`) $\rightarrow$ **`ဥက္ကဋ္ဌ`** / **`ဥက္က...`** (`ဥက္ကာ`, `ဥက္ကံ`, `ဥက္ကလာ`)
  - `ဂြိုလ်` $\rightarrow$ **`ဂြိုဟ်`**
  - `မင်ဂလာ` $\rightarrow$ **`မင်္ဂလာ`**, `သင်ဘော` $\rightarrow$ **`သင်္ဘော`**, `သင်ချာ` $\rightarrow$ **`သင်္ချာ`**, `စင်ကာပူ` $\rightarrow$ **`စင်္ကာပူ`**, `အင်ကျီ` $\rightarrow$ **`အင်္ကျီ`**, `အင်ဂါ` / `အင်းါ` (`tif;g`) $\rightarrow$ **`အင်္ဂါ`**, `အင်ဂလိပ်` $\rightarrow$ **`အင်္ဂလိပ်`**, `သင်ကြန်` / `သင်းကြန်` $\rightarrow$ **`သင်္ကြန်`**, `ဘင်ဂလား` $\rightarrow$ **`ဘင်္ဂလား`**, `တနင်ဂနွေ` $\rightarrow$ **`တနင်္ဂနွေ`**, `တနင်သာရီ` / `တနင်းသာရီ` $\rightarrow$ **`တနင်္သာရီ`**
  - `င` + `ff` $\rightarrow$ **`င်္`** (kinzi, no `Shift+f` needed), and `k` / `l` / `;` right after `္` (or `င်္`) automatically type **`ဒ`** / **`ဓ`** / **`ဂ`** with habitual double-taps (`kk`/`ll`/`;`) absorbed (e.g. `အင်္` + `;` or `;;` $\rightarrow$ `အင်္ဂ`, `ဗုဒ္` + `l` or `ll` $\rightarrow$ **`ဗုဒ္ဓ`**, `သမုဒ္` + `k` or `kk` $\rightarrow$ **`သမုဒ္ဒ`**)
  - `ယောကျာ်း` $\rightarrow$ **`ယောက်ျား`**
- `..` $\rightarrow$ `။`, and a 3rd `.` turns `။` into `...` (three ASCII dots).

---

## Full Double-Tap Key Reference

See [Standard (`docs/standard.md`)](standard.md#double-tap-key-reference) for the complete unshifted $\rightarrow$ `Shift` double-tap key table, triple-tap revert behavior, and pre-vowel `ေ` reordering.
