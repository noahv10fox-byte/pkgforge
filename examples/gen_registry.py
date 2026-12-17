import os, json
root = os.path.join(os.path.dirname(__file__), "registry")
for ver in ["1.0.0", "2.0.0"]:
    d = os.path.join(root, "foo", ver)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "metadata.json"), "w") as f:
        json.dump({"name": "foo", "version": ver, "dependencies": {}}, f)
    with open(os.path.join(d, "foo.py"), "w") as f:
        f.write(f"VERSION='{ver}'\n")
d = os.path.join(root, "bar", "1.0.0")
os.makedirs(d, exist_ok=True)
with open(os.path.join(d, "metadata.json"), "w") as f:
    json.dump({"name": "bar", "version": "1.0.0", "dependencies": {"foo": ">=1.0.0"}}, f)
with open(os.path.join(d, "bar.py"), "w") as f:
    f.write("import foo\n")
print("wrote registry", root)