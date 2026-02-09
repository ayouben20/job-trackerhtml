#!/bin/bash
# JobTrack Pro Ultimate - Android Build Script
# Requirement: ANDROID_HOME environment variable must be set.

echo "Starting Android Build for JobTrack Pro Ultimate..."

# 1. Sync Capacitor
echo "Syncing Capacitor Android..."
npx cap sync android

# 2. Navigate to Android folder
cd android

# 3. Build APK
echo "Building Debug APK..."
./gradlew assembleDebug

# 4. Success Message
echo ""
echo "==================================================="
echo "Build Complete!"
echo "APK Location: $(pwd)/app/build/outputs/apk/debug/app-debug.apk"
echo "==================================================="
