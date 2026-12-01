# Run an application from the command line

Create a project with the [Initializer](../../getting-started.md), select a desktop target, and extract the downloaded project. Open a terminal in the project directory and run:

```sh
./gradlew :platform-desktop:run
```

On Windows PowerShell, use `.\gradlew.bat :platform-desktop:run`. The project includes the Gradle wrapper; install JDK 21 and follow the generated README for any additional prerequisites.

Your game code is in the `app` module. Continue with [Your first application](../../application.md), then see [Debug, build and distribute](../../building.md) for the other platforms and release tasks.
