#!/bin/bash
# Builds and signs the APK without Gradle.
# Ubuntu: apt install aapt apksigner zipalign dalvik-exchange libandroid-23-java default-jdk-headless
# Usage: KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
set -euo pipefail
cd "$(dirname "$0")"
SDK=${SDK_JAR:-/usr/lib/android-sdk/platforms/android-23/android.jar}
rm -rf build; mkdir -p build/classes
javac -nowarn --release 8 -cp "$SDK" -d build/classes android/src/ca/amir/ptecore/*.java
dalvik-exchange --dex --min-sdk-version=24 --output=build/classes.dex build/classes
aapt package -f -M android/AndroidManifest.xml -S android/res -A assets -I "$SDK" -0 mp3 -0 arsc -F build/u.apk
(cd build && aapt add u.apk classes.dex >/dev/null)
zipalign -f -p 4 build/u.apk build/a.apk
apksigner sign --ks "$KEYSTORE" --ks-pass env:KEYPASS --out build/core-practice.apk build/a.apk
apksigner verify --verbose build/core-practice.apk | head -4
