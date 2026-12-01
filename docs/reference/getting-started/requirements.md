# Requirements

Requirements depend on your project, its target platforms and the features it uses. The [Initializer](../../getting-started.md) generates a project with the modules and launchers you select.

## Developing a game

Install JDK 21 to run Gradle for a generated project, and use the included Gradle wrapper. The project may select a different Java toolchain for compilation; follow its README for the exact requirements. See [Debug, build and distribute](../../building.md) for platform-specific tasks.

Desktop development needs a supported graphics backend and drivers. Android builds need the Android SDK; iOS builds require macOS, Xcode and the iOS SDK. Device builds and distribution may also require platform signing credentials.

## Running a game

The engine's Java artifacts require Java 11 or newer. A packaged game may include its own Java runtime. Android uses its own runtime and platform API levels: Java bytecode compatibility alone does not guarantee that every Java API is available. iOS applications use a native build.

Graphics capabilities and minimum operating-system versions depend on your application's renderer, dependencies and content. Test your packaged game on representative target devices rather than relying on a single hardware specification.

## Building the engine

To change the engine itself, see [Building from source](build_from_sources.md). Its build JDK and toolchains can differ from those of a game project.
