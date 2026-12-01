# Engine source structure

The [jMonkeyEngine repository](https://github.com/jMonkeyEngine/jmonkeyengine) is a multi-project Gradle build. Its top-level `jme3-*` directories are modules, each with its own source and resources. Use the Gradle wrapper at the repository root to build them.

| Module | Purpose |
| --- | --- |
| `jme3-core` | Scene graph, application framework, assets, input, rendering interfaces and math. |
| `jme3-desktop`, `jme3-lwjgl3` | Desktop integration and the LWJGL backend. |
| `jme3-android`, `jme3-ios` | Platform integration. |
| `jme3-effects`, `jme3-terrain` | Effects and terrain. |
| `jme3-plugins` | Additional asset loaders, including glTF support. |
| `jme3-jbullet`, `jme3-networking`, `jme3-niftygui` | Optional physics, networking and UI integration. |
| `jme3-examples`, `jme3-testdata` | Engine examples and their sample assets. |
| `jme3-nativeimage-plugin`, `jme3-saferallocator` | Native Image build support and native memory allocation. |

See the repository's `settings.gradle` for the modules in your checkout. To build the engine, follow [Building from source](build_from_sources.md). For a game project, use the [Initializer](../../getting-started.md) instead of building the engine yourself.
