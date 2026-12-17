import os, json, shutil


def project_file():
    return os.path.join(os.getcwd(), "pkgforge.json")


def load_project():
    p = project_file()
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f)
    return {"name": os.path.basename(os.getcwd()), "version": "0.1.0", "dependencies": {}}


def save_project(proj):
    with open(project_file(), "w") as f:
        json.dump(proj, f, indent=2)


def installed_dir():
    return os.path.join(os.getcwd(), "installed")


def lock_file():
    return os.path.join(os.getcwd(), "pkgforge.lock")


def install_resolved(resolved, registry):
    actions = []
    idir = installed_dir()
    os.makedirs(idir, exist_ok=True)
    try:
        for name, ver in resolved.items():
            src = registry[name][ver]["path"]
            dst = os.path.join(idir, name)
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("metadata.json"))
            actions.append(("install", name, dst))
        with open(lock_file(), "w") as f:
            json.dump(resolved, f, indent=2, sort_keys=True)
    except Exception:
        for act, name, dst in reversed(actions):
            if os.path.exists(dst):
                shutil.rmtree(dst)
        raise


def uninstall(name):
    dst = os.path.join(installed_dir(), name)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    if os.path.exists(lock_file()):
        with open(lock_file()) as f:
            lock = json.load(f)
        lock.pop(name, None)
        with open(lock_file(), "w") as f:
            json.dump(lock, f, indent=2, sort_keys=True)