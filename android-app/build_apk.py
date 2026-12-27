#!/usr/bin/env python3
"""Build The Last Bell Android APK (debug-signed) from this repository.

Pipeline: Vite client build -> stage assets -> aapt2 compile/link ->
smali assembly -> add classes.dex -> official apksigner (v1+v2+v3).

Third-party build tools are expected under TLB_TOOLS (default /tmp/tools);
see README_APK.md for the exact download commands. No Android SDK install
is required.

Usage:
  python3 android-app/build_apk.py [--skip-client] [--skip-art]
Output: TheLastBell-v4.6.0.apk in the repository root.
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, "android-app")
STAGE = os.path.join(APP, "build")
TOOLS = os.environ.get("TLB_TOOLS", "/tmp/tools")

AAPT2 = os.path.join(TOOLS, "apktool-src/brut.apktool/apktool-lib/src/main/resources/prebuilt/linux/aapt2")
FRAMEWORK_JAR = os.path.join(TOOLS, "apktool-src/brut.apktool/apktool-lib/src/main/resources/prebuilt/android-framework.jar")
JAVA = os.path.join(TOOLS, "jdk4py_pkg/jdk4py/java-runtime/bin/java")
KEYTOOL = os.path.join(TOOLS, "jdk4py_pkg/jdk4py/java-runtime/bin/keytool")
APKSIGNER_JAR = os.path.join(TOOLS, "postar/package/lib/apksigner.jar")
OUT_APK = os.path.join(ROOT, "TheLastBell-v4.6.0.apk")
KEYSTORE = os.path.join(STAGE, "debug.keystore")
KS_PASS = "android"
ALIAS = "tlb"


def run(cmd, cwd=None):
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=cwd, check=True)


def check_tools():
    missing = [p for p in (AAPT2, FRAMEWORK_JAR, JAVA, KEYTOOL, APKSIGNER_JAR) if not os.path.isfile(p)]
    if missing:
        raise SystemExit("Missing build tools:\n  " + "\n  ".join(missing) + "\nSee android-app/README_APK.md")
    pillow = os.path.join(TOOLS, "pillow_pkg")
    if os.path.isdir(pillow):
        os.environ["PYTHONPATH"] = pillow + os.pathsep + os.environ.get("PYTHONPATH", "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-client", action="store_true", help="reuse existing dist/client")
    ap.add_argument("--skip-art", action="store_true", help="reuse existing splash/icons")
    args = ap.parse_args()

    check_tools()
    if not args.skip_art:
        run([sys.executable, os.path.join(APP, "make_art.py")])
    if not args.skip_client:
        run(["npx", "vite", "build", "--base=./"], cwd=ROOT)
    dist_client = os.path.join(ROOT, "dist", "client")
    if not os.path.isfile(os.path.join(dist_client, "index.html")):
        raise SystemExit(f"client build not found at {dist_client} (run without --skip-client)")

    assets_stage = os.path.join(STAGE, "assets")
    if os.path.isdir(assets_stage):
        shutil.rmtree(assets_stage)
    os.makedirs(assets_stage)
    shutil.copytree(dist_client, os.path.join(assets_stage, "www"))
    shutil.copy(os.path.join(APP, "assets-src", "splash.jpg"), os.path.join(assets_stage, "splash.jpg"))

    compiled = os.path.join(STAGE, "compiled.zip")
    run([AAPT2, "compile", "--dir", os.path.join(APP, "res"), "-o", compiled])
    unsigned = os.path.join(STAGE, "unsigned.apk")
    run([AAPT2, "link", "-o", unsigned,
         "--manifest", os.path.join(APP, "AndroidManifest.xml"),
         "-I", FRAMEWORK_JAR, "-A", assets_stage, compiled])

    dex = os.path.join(STAGE, "classes.dex")
    run([sys.executable, os.path.join(APP, "assemble_dex.py"),
         os.path.join(APP, "smali"), dex])

    with_dex = os.path.join(STAGE, "withdex.apk")
    shutil.copy(unsigned, with_dex)
    with zipfile.ZipFile(with_dex, "a", zipfile.ZIP_DEFLATED) as zf:
        zf.write(dex, "classes.dex")

    if not os.path.isfile(KEYSTORE):
        os.makedirs(STAGE, exist_ok=True)
        run([KEYTOOL, "-genkeypair", "-keystore", KEYSTORE,
             "-storepass", KS_PASS, "-keypass", KS_PASS, "-alias", ALIAS,
             "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000",
             "-storetype", "PKCS12", "-dname", "CN=The Last Bell, O=Avinash Kumar, C=IN"])

    signed = os.path.join(STAGE, "signed.apk")
    run([JAVA, "-jar", APKSIGNER_JAR, "sign",
         "--ks", KEYSTORE, "--ks-pass", f"pass:{KS_PASS}",
         "--key-pass", f"pass:{KS_PASS}", "--ks-key-alias", ALIAS,
         "--v1-signing-enabled", "true", "--v2-signing-enabled", "true",
         "--v3-signing-enabled", "true", "--out", signed, with_dex])
    run([JAVA, "-jar", APKSIGNER_JAR, "verify", "--verbose", "--print-certs", signed])

    shutil.copy(signed, OUT_APK)
    digest = hashlib.sha256(open(OUT_APK, "rb").read()).hexdigest()
    print(f"\nAPK ready: {OUT_APK}")
    print(f"size:   {os.path.getsize(OUT_APK)} bytes")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
