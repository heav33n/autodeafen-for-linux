#!/usr/bin/env python3
"""Checks that a finished .geode has everything the mod needs on Linux."""
import json, pathlib, sys, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
mod = json.loads((root / "mod.json").read_text(encoding="utf-8"))
fails = 0

def check(name, ok):
    global fails
    print("PASS" if ok else "FAIL", name)
    fails += not ok

with zipfile.ZipFile(sys.argv[1]) as package:
    names = set(package.namelist())
    def read(name):
        return package.read(name) if name in names else b""

    resources = f"resources/{mod['id']}/"
    script = read(resources + "autodeafen-start")
    check("script is included", script == (root / "helper/autodeafen-start").read_bytes())
    check("script starts with #!/bin/sh", script.startswith(b"#!/bin/sh\n"))
    check("script has Linux line endings", script != b"" and b"\r" not in script)
    helper = read(resources + "autodeafen-helper")
    check("helper is the one that was tested", helper == (root / "build-helper/autodeafen-helper").read_bytes())
    check("helper is a 64-bit Linux program", helper[:5] == b"\x7fELF\x02" and helper[18:20] == b"\x3e\x00")
    check("Windows mod is included", read(mod["id"] + ".dll")[:2] == b"MZ")
    check("logo is included", read("logo.png")[:4] == b"\x89PNG")
    packed = json.loads(read("mod.json") or b"{}")
    check("version matches", packed.get("version") == mod["version"])
    check("Geode version matches", packed.get("geode") == mod["geode"])

print(f"{fails} failed")
sys.exit(fails != 0)
