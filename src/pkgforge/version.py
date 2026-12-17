def parse_version(v):
    parts = v.split(".")
    out = []
    for p in parts:
        num = ""
        for ch in p:
            if ch.isdigit():
                num += ch
            else:
                break
        out.append(int(num) if num else 0)
    while len(out) < 3:
        out.append(0)
    return tuple(out)


def satisfies(version, constraint):
    if constraint in ("*", "", None):
        return True
    constraint = constraint.strip()
    for op in (">=", "<=", "==", "=", ">", "<"):
        if constraint.startswith(op):
            ver = constraint[len(op):].strip()
            v = parse_version(version)
            c = parse_version(ver)
            if op == ">=":
                return v >= c
            if op == "<=":
                return v <= c
            if op == ">" :
                return v > c
            if op == "<":
                return v < c
            if op in ("==", "="):
                return v == c
    return parse_version(version) == parse_version(constraint)