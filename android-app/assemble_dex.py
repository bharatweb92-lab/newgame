#!/usr/bin/env python3
"""Assemble smali sources into classes.dex.

Uses Apktool's bundled smali assembler (brut.androlib.src.SmaliBuilder)
through JPype on the JDK provided by the PyPI `jdk4py` package.
Tool locations come from TLB_TOOLS (default: /tmp/tools), see README_APK.md.

Usage: python3 assemble_dex.py <smali_dir> <out_classes.dex>
"""
import glob
import os
import sys


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: assemble_dex.py <smali_dir> <out_classes.dex>")
    smali_dir, out_dex = sys.argv[1], sys.argv[2]
    tools = os.environ.get("TLB_TOOLS", "/tmp/tools")

    jpype_pkg = os.path.join(tools, "jpype_pkg")
    if os.path.isdir(jpype_pkg):
        sys.path.insert(0, jpype_pkg)
    import jpype

    candidates = sorted(glob.glob(os.path.join(tools, "jdk4py_pkg", "**", "libjvm.so"), recursive=True))
    if not candidates:
        raise SystemExit("libjvm.so not found under TLB_TOOLS/jdk4py_pkg — see README_APK.md")
    apktool_jar = os.path.join(tools, "postar/package/lib/apktool.jar")
    if not os.path.isfile(apktool_jar):
        raise SystemExit(f"apktool.jar not found at {apktool_jar} — see README_APK.md")

    jpype.startJVM(candidates[0], convertStrings=True, classpath=[apktool_jar])
    try:
        builder = jpype.JClass("brut.androlib.src.SmaliBuilder")
        builder.build(
            jpype.JClass("brut.directory.ExtFile")(smali_dir),
            jpype.JClass("java.io.File")(out_dex),
            28,
        )
    finally:
        jpype.shutdownJVM()
    print(f"assembled {out_dex} ({os.path.getsize(out_dex)} bytes)")


if __name__ == "__main__":
    main()
