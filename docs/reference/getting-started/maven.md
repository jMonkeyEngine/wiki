# Engine dependencies

Engine modules are published under the Maven group `org.jmonkeyengine`. The [Initializer](../../getting-started.md) creates a Gradle project and selects the modules for your chosen platforms. You can also add modules to an existing Gradle or Maven project.

For example, in a Gradle `build.gradle` file:

```groovy
repositories {
    mavenCentral()
}

dependencies {
    implementation 'org.jmonkeyengine:jme3-core:<jme-version>'
    implementation 'org.jmonkeyengine:jme3-desktop:<jme-version>'
    runtimeOnly 'org.jmonkeyengine:jme3-lwjgl3:<jme-version>'
}
```

Replace `<jme-version>` with a published version and use the same engine version for all modules. Add `jme3-plugins`, `jme3-effects` and other modules as needed. Platform launchers and native dependencies need additional configuration; use the generated project as a starting point.

Browse [jMonkeyEngine artifacts on Maven Central](https://central.sonatype.com/namespace/org.jmonkeyengine) and see [Engine source structure](jme3_source_structure.md) for an overview of common modules.
