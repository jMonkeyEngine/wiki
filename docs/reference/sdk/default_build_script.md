# Gradle build tasks

The [Initializer](../../getting-started.md) generates a Gradle wrapper and modules
for your selected targets. Run commands from the project root; on Windows use
`gradlew.bat` in place of `./gradlew`.

```sh
./gradlew tasks
./gradlew :platform-desktop:run
./gradlew :platform-desktop:distZip
```

The desktop tasks exist when that platform was selected. For Android and iOS
release tasks, signing and output locations, see [Build release packages](../../building.md).
Consult the generated README when a project uses different options.
