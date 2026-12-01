# Build for iOS

Select iOS in the [Initializer](../../getting-started.md) and use a macOS host
with Xcode and its command-line tools. Configure the bundle identifier,
development team and signing/provisioning, then run from the project root:

```sh
./gradlew :platform-ios:buildIosApp
```

See [Build release packages](../../building.md) for reflection metadata and
[libJGLIOS](https://github.com/NostrGameEngine/libJGLIOS) for current toolchain,
signing and resource details. Test the generated application on the intended
simulators and physical devices.
