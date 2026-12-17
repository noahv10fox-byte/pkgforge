import argparse, json, os
from .registry import load_registry
from .project import load_project, save_project, install_resolved, uninstall, installed_dir
from .resolver import resolve


def main():
    parser = argparse.ArgumentParser(prog="pkgforge")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    p = sub.add_parser("add")
    p.add_argument("name")
    p.add_argument("constraint", nargs="?", default="*")
    p = sub.add_parser("remove")
    p.add_argument("name")
    sub.add_parser("install")
    sub.add_parser("list")
    sub.add_parser("lock")
    args = parser.parse_args()

    if args.command == "init":
        if not os.path.exists("pkgforge.json"):
            save_project({"name": os.path.basename(os.getcwd()), "version": "0.1.0", "dependencies": {}})
        print("initialized")
        return
    if args.command == "add":
        proj = load_project()
        proj.setdefault("dependencies", {})[args.name] = args.constraint
        save_project(proj)
        print("added", args.name)
        return
    if args.command == "remove":
        proj = load_project()
        proj.get("dependencies", {}).pop(args.name, None)
        save_project(proj)
        uninstall(args.name)
        print("removed", args.name)
        return
    if args.command == "install":
        proj = load_project()
        deps = proj.get("dependencies", {})
        reqs = {k: [v] for k, v in deps.items()}
        reg = load_registry()
        resolved = resolve(reqs, reg)
        if resolved is None:
            raise SystemExit("resolution failed")
        install_resolved(resolved, reg)
        print("installed", resolved)
        return
    if args.command == "list":
        d = installed_dir()
        if os.path.isdir(d):
            for n in sorted(os.listdir(d)):
                print(n)
        return
    if args.command == "lock":
        proj = load_project()
        deps = proj.get("dependencies", {})
        reqs = {k: [v] for k, v in deps.items()}
        reg = load_registry()
        resolved = resolve(reqs, reg)
        if resolved is None:
            raise SystemExit("resolution failed")
        with open("pkgforge.lock", "w") as f:
            json.dump(resolved, f, indent=2, sort_keys=True)
        print("locked", resolved)
        return


if __name__ == "__main__":
    main()