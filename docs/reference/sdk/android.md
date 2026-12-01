# Build for Android

Select Android when creating a project with the [Initializer](../../getting-started.md).
Install the Android SDK and set `ANDROID_HOME` or `sdk.dir` in `local.properties`.
From the generated project root, build a release APK or Android App Bundle:

```sh
./gradlew :platform-android:assembleRelease
./gradlew :platform-android:bundleRelease
```

Configure your own release signing credentials before distribution. Outputs
are under `platform-android/build/outputs/`. See [Build release packages](../../building.md)
and the generated README for prerequisites, signing and target-specific details.
Test the signed package on representative Android devices.
