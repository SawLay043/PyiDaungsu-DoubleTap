import struct, re, sys

base = r"G:\XAMPP\Sawty Projects\PyiDaungsu-DoubleTap\reference"
vk_src = open(base + r"\virtual_keys.rs", encoding="utf-8").read()
vk_map = {}
for m in re.finditer(r"(Vk[A-Za-z0-9_]+)\s*=\s*(0x[0-9A-Fa-f]+|\d+)", vk_src):
    vk_map[int(m.group(2), 0)] = m.group(1)

data = open(base + r"\Pyidaungsu MM.km2", "rb").read()
pos = 0
def read_u8():
    global pos
    v = data[pos]; pos += 1; return v
def read_u16():
    global pos
    v = struct.unpack_from("<H", data, pos)[0]; pos += 2; return v

magic = data[pos:pos+4]; pos += 4
major, minor = read_u8(), read_u8()
str_cnt, info_cnt, rule_cnt = read_u16(), read_u16(), read_u16()
opts = [read_u8() for _ in range(4)]
if major == 1 and minor >= 5:
    opts.append(read_u8())
    read_u8()

lines = []
lines.append(f"Magic={magic} v{major}.{minor} strings={str_cnt} info={info_cnt} rules={rule_cnt} opts={opts}")

for i in range(str_cnt):
    l = read_u16()
    raw = data[pos:pos+l*2]; pos += l*2
    s = raw.decode("utf-16-le")
    codes = " + ".join(f"U{ord(c):04X}" for c in s)
    lines.append(f"S[{i}] = {repr(s)} | {codes}")

for i in range(info_cnt):
    iid = data[pos:pos+4]; pos += 4
    l = read_u16()
    raw = data[pos:pos+l]; pos += l
    try:
        txt = raw.decode("utf-8")
    except Exception:
        txt = repr(raw)
    lines.append(f"Info[{i}] id={iid} len={l} val={txt}")

def decode_elems(n):
    global pos
    out = []
    rem = n
    last_and = False
    while rem > 0:
        op = read_u16(); rem -= 1
        if op == 0x00F0:
            sl = read_u16(); rem -= 1
            raw = data[pos:pos+sl*2]; pos += sl*2; rem -= sl
            s = raw.decode("utf-16-le")
            out.append(" ".join(f"U{ord(c):04X}" if ord(c)>=0x1000 or ord(c)<0x20 else repr(c) for c in s))
            last_and = False
        elif op == 0x00F1:
            idx = read_u16(); rem -= 1
            out.append(f"$S{idx}")
            last_and = False
        elif op == 0x00F2:
            idx = read_u16(); rem -= 1
            out.append(f"${idx}")
            last_and = False
        elif op == 0x00F3:
            val = read_u16(); rem -= 1
            if last_and:
                out.append(vk_map.get(val, f"VK_{val:#x}"))
            else:
                out.append("NULL" if val == 1 else f"PRE({val})")
            last_and = False
        elif op == 0x00F4:
            mod = read_u16(); rem -= 1
            out.append("[*]" if mod == 0x00F5 else ("[!]" if mod == 0x00F7 else f"MOD({mod:#x})"))
            last_and = False
        elif op == 0x00F6:
            out.append("&")
            last_and = True
        elif op == 0x00F8:
            out.append("ANY")
            last_and = False
        elif op == 0x00F9:
            idx = read_u16(); rem -= 1
            out.append(f"SWITCH({idx})")
            last_and = False
        else:
            out.append(f"OP({op:#x})")
            last_and = False
    return " ".join(out)

for i in range(rule_cnt):
    lhs_len = read_u16()
    lhs = decode_elems(lhs_len)
    rhs_len = read_u16()
    rhs = decode_elems(rhs_len)
    lines.append(f"R[{i}]: {lhs} => {rhs}")

out_path = base + r"\Pyidaungsu_MM_dumped.txt"
open(out_path, "w", encoding="utf-8").write("\n".join(lines))
print(f"Wrote {len(lines)} lines to {out_path}")

