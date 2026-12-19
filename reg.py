import re

def reg(cc):
    try:
        match = ''.join(re.findall(r'\d+', str(cc)))
        n = match[:16]
        mm = match[16:18]
        yy = match[18:20]
        if yy == '20':
            yy = match[18:22]
            cvc = match[22:26] if n.startswith("3") else match[22:25]
        else:
            cvc = match[20:24] if n.startswith("3") else match[20:23]
        if not re.match(r'^\d{16}$', n): return None
        if not re.match(r'^\d{3,4}$', cvc): return None
        return f"{n}|{mm}|{yy}|{cvc}"
    except Exception:
        return None