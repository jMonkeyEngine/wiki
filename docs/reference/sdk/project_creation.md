# Create a code-first project

Use the [jMonkeyEngine Initializer](../../getting-started.md) to select
your platforms, engine modules and optional community modules, then download
the generated Gradle project. Open it with your preferred Java IDE or editor.
See [Create a project](../../getting-started.md) for the full walkthrough.

Place shared Java code and assets in the generated `app` module. To run a
selected desktop target from the project root:

```sh
./gradlew :platform-desktop:run
```

On Windows, use `gradlew.bat`. The generated README documents the targets and
prerequisites for your selections. Continue with [your first application](../../application.md)
and the [beginner tutorials](../tutorials/beginner/beginner.md).
