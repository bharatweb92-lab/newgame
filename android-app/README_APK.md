# THE LAST BELL — Android APK

`TheLastBell-v4.6.0.apk` (repository root) is the game client wrapped in a
small native Android shell (hand-written smali — no Android SDK needed to
build it, see *Rebuilding* below).

## What the APK does

- **Splash screen (3 seconds):** horror poster — black fog, blood-red glow,
  golden bell, “THE LAST BELL”, “Some classrooms should remain empty” and
  **“MADE BY AVINASH KUMAR”**. During the splash the app asks for
  microphone, file/media and notification permissions.
- **Landscape + fullscreen:** the activity is locked to landscape and runs
  in immersive fullscreen (status/navigation bars hidden).
- **Bundled game:** the full Vite client (3D school, models, foley audio,
  mobile controls) ships inside the APK under `assets/www/` and is served
  by the WebView to a secure origin (`https://thelastbell.app`), so ES
  modules, fetch, storage and mic all work offline.
- **Voice chat:** the WebView permission handler grants audio-capture to
  the game when voice is enabled (OS mic permission is asked on the splash).

## ⚠ Multiplayer needs a server — read this

The APK contains only the client. Matches are hosted by the Node/Colyseus
server in this repo’s `server/` folder, so **deploy that server first**
(about 5 minutes, free):

1. Push/merge this branch to `main` on GitHub.
2. On [render.com](https://render.com) choose **New → Blueprint**, connect
   this repository — `render.yaml` creates the free `the-last-bell`
   service (Singapore region). Wait for the first deploy to go live.
3. Install the APK and launch it. On first run it **asks for the server
   address**: enter the Render URL, e.g.
   `https://the-last-bell.onrender.com`, and tap OK.
4. Create or join a room with the code, exactly like the web version.

Notes:

- If you just tap OK/leave it empty, the app defaults to
  `https://thelastbell.vercel.app`. That deployment is a static web host
  and cannot run the match server, so multiplayer needs the Render URL.
- To change the server later: Android **Settings → Apps → THE LAST BELL →
  Storage → Clear storage**, then relaunch (it will ask again).
- Everyone must use the same server + this same APK version.
- Without a reachable server the menu still loads, but rooms/matches
  cannot start.

## Rebuilding the APK

Requirements: Node 22+, Python 3.10+. Build tools are fetched once into
`/tmp/tools` (override with `TLB_TOOLS`):

```bash
# Apktool's aapt2 + framework jar (source clone carries the binaries)
git clone --depth 1 https://github.com/iBotPeaches/Apktool.git /tmp/tools/apktool-src

# Official apksigner.jar + Apktool smali assembler jar (npm tarballs)
mkdir /tmp/tools/postar && npm pack @postar/apktool-node
tar xf postar-apktool-node-*.tgz -C /tmp/tools/postar --strip-components=1

# JVM (runs smali + apksigner) and helpers via PyPI
pip install --target /tmp/tools/jdk4py_pkg jdk4py
pip install --target /tmp/tools/jpype_pkg jpype1
pip install --target /tmp/tools/pillow_pkg pillow

# The build
npm ci --include=dev --strict-ssl=false   # if your network proxy breaks npm TLS
python3 android-app/build_apk.py
```

Output: `TheLastBell-v4.6.0.apk` in the repository root, signed v1+v2+v3
with the debug keystore generated in `android-app/build/debug.keystore`
(alias `tlb`, password `android`). The keystore is **not** committed —
back it up: installing an update signed with a *different* key requires
uninstalling first. Generate your own long-term keystore before any
public/Play distribution.

## Layout

- `AndroidManifest.xml` — landscape activity, permissions, icon.
- `smali/com/bharatweb/lastbell/` — `MainActivity` (splash → permissions →
  3 s timer → fullscreen WebView), `$1` splash timer, `$Client`
  (asset interceptor for `https://thelastbell.app` + mic permission grant).
- `make_art.py` — generates `assets-src/splash.jpg` and launcher icons.
- `assemble_dex.py` — smali → `classes.dex` via Apktool’s smali (JPype).
- `build_apk.py` — full pipeline (Vite build → aapt2 → dex → apksigner).
- Client side: `client/src/multiplayer/NetClient.ts` gained the
  server-URL override (`localStorage tlb.serverUrl`,
  `window.__TLB_SERVER_URL__`, or build-time `VITE_SERVER_URL`) and the
  first-run prompt used by the APK. The web build is unaffected.
