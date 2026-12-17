import os, json


def registry_root():
    return os.environ.get("PKGFORGE_REGISTRY", os.path.join(os.getcwd(), "registry"))


def load_registry(root=None):
    root = root or registry_root()
    reg = {}
    if not os.path.isdir(root):
        return reg
    for name in os.listdir(root):
        ndir = os.path.join(root, name)
        if not os.path.isdir(ndir):
            continue
        reg[name] = {}
        for ver in os.listdir(ndir):
            vdir = os.path.join(ndir, ver)
            if not os.path.isdir(vdir):
                continue
            meta_path = os.path.join(vdir, "metadata.json")
            if os.path.exists(meta_path):
                with open(meta_path) as f:
                    meta = json.load(f)
            else:
                meta = {"name": name, "version": ver, "dependencies": {}}
            meta.setdefault("name", name)
            meta.setdefault("version", ver)
            meta.setdefault("dependencies", {})
            reg[name][ver] = {"meta": meta, "path": vdir}
    return reg