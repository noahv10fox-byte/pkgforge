import copy
from .version import satisfies


def resolve(requirements, registry):
    reqs = {k: list(v) if isinstance(v, list) else [v] for k, v in requirements.items()}

    def solve(remaining, installed):
        if not remaining:
            return dict(installed)
        name = sorted(remaining.keys())[0]
        constraints = remaining[name]
        if name not in registry:
            return None
        def vkey(x):
            return tuple(int(p) if p.isdigit() else 0 for p in x.split("."))
        candidates = sorted(registry[name].keys(), key=vkey, reverse=True)
        for ver in candidates:
            if not all(satisfies(ver, c) for c in constraints):
                continue
            if name in installed and installed[name] != ver:
                continue
            new_installed = dict(installed)
            new_installed[name] = ver
            new_remaining = copy.deepcopy(remaining)
            del new_remaining[name]
            meta = registry[name][ver]["meta"]
            ok = True
            for dep, constr in meta.get("dependencies", {}).items():
                c = constr if isinstance(constr, str) else str(constr)
                if dep in new_remaining:
                    new_remaining[dep].append(c)
                elif dep in new_installed:
                    if not satisfies(new_installed[dep], c):
                        ok = False
                        break
                else:
                    new_remaining[dep] = [c]
            if not ok:
                continue
            result = solve(new_remaining, new_installed)
            if result is not None:
                return result
        return None

    return solve(reqs, {})