# PitchTrack – cricket ball tracking app (Android)

Record or upload a delivery and get:
- **Speed** (km/h and mph) at release and after pitching
- **Turn / seam movement** after pitching (degrees, direction, and cm of deviation at the stumps)
- **Length** (yorker / full / good / short of length / short) and distance from the batter's stumps
- **Line** (leg / middle / off stump / corridor / wide) in cm from middle stump
- **Ball tracking**: trajectory drawn over the video, a pitch map, a rotatable 3D path and a
  projected "hitting / missing the stumps" call

Everything runs on the phone. No internet or account needed.

## Get the APK (free, about 5 minutes, no software to install)
1. Create a free account at github.com (skip if you have one).
2. Create a new repository (any name, can be private).
3. Click **"uploading an existing file"** and drag in **everything inside this folder**
   (`.github`, `android`, `dist`, `web`, `build.py`, `README.md`). Commit.
   *Tip:* the `.github` folder is hidden on some computers; make sure it's included.
4. Open the **Actions** tab. The **Build APK** job starts by itself (takes ~3 minutes).
5. Open the finished run, scroll to **Artifacts**, download **PitchTrack-apk**, unzip it on your phone and
   open `PitchTrack.apk`. Allow "install unknown apps" for your browser/files app when Android asks.

## Or build with Android Studio
Open the `android` folder, let it sync, copy `dist/index.html` into `android/app/src/main/assets/`
(already done in this package), then **Build > Build APK(s)**.

## How to film for best results
- Phone on a tripod/fence **behind the stumps**, ~1 m to one side, as high as possible (2–3 m).
  Zoom so the pitch fills most of the frame. Keep the bowler's release in shot.
- Use 60 fps or higher. For uploaded slow-motion clips, select the slow-motion factor.
- Calibrate once: tap the 4 corners of the crease box, then the top of the middle stump at each end.
  As long as the phone doesn't move, every recording after that is analysed the moment you press stop.

## Accuracy (tested on simulated deliveries with known answers)
| Setup | Speed | Turn | Length | Line |
|---|---|---|---|---|
| 60–120 fps, ball seen from release | within ~3–5% | ~0.2–0.4° | ~0.2 m | ~2 cm |
| 30 fps | ~10% | ~0.5° | ~0.3 m | ~3 cm |
| Ball first seen mid-flight | can read up to ~10% low (the app warns you) | | | |

One phone camera can't match multi-camera Hawk-Eye; treat readings as good training estimates.

## Project layout
- `web/` app source: `core.js` (calibration, detection, tracking, 3D fit), `ui.js`, `style.css`, `body.html`
- `build.py` bundles `web/` into `dist/index.html`
- `android/` WebView wrapper (camera permission, video picker, back button). No third-party libraries.
- `.github/workflows/build-apk.yml` cloud build that outputs the APK
