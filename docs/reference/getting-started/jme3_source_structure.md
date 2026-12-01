# jMonkeyEngine 3 — Source Structure

An overview of the source structure of the JME3 project. In order to support both Desktop and Android Java platforms, it was necessary to split the source code into several parts. This wiki page describes the packages and their purpose. Status: Up-to-date for JME3 beta.

## Structure of src directory

You can build jME using the included build.xml script: `ant clean; ant jar; ant run` When building the sources in a project created with another IDE, include every folder under `src` in the project as its own separate source root.

### Core

| Source Package   | Description                                                                                        |
|------------------|----------------------------------------------------------------------------------------------------|
| src/core         | The main package. Must always be included, as all other packages depend on it.                     |
| src/core-effects | Core effects like Water, PSSM etc.                                                                 |
| src/core-data    | Basic material definitions, shaders and fonts that are needed by most jME3 applications.           |
| src/core-plugins | Important asset plugins, such as .j3o model loader, .obj loader, font loader, basic image loaders. |
| src/desktop      | Must be included if deploying on desktop, applet or web start. **Exclude Android**                 |
| src/android      | Must be included if deploying on the Android platform. **Exclude Desktop**                         |
| src/lwjgl        | LWJGL OpenGL display implementation. **Exclude Android**                                           |

### Physics

| Source Package                 | Description                                                                                                                                  |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| \* src/jbullet                 | Game Physics Engine, based on the jBullet framework. Desktop only. **Exclude Bullet**                                                        |
| \* src/bullet                  | Game Physics Engine, based on the native Bullet framework. Needs jme3-bullet-native or jme3-bullet-native-android (beta) **Exclude jBullet** |
| src/bullet-native              | Native Bullet implementation C++ classes. **Exclude jBullet**                                                                                |
| src/jme3-bullet-native-android | Native libraries needed for bullet (not jbullet) on android.                                                                                 |

!!! note
    \* Only one of the physics libraries can be used at a time as they replace each other.

    - jbullet

    or

    - bullet

      - with one or both “natives” library

        - bullet-native

        - jme3-bullet-native-android

### Plugins and Extra packages

| Source Package | Description                                                                                          |
|----------------|------------------------------------------------------------------------------------------------------|
| src/ogre       | Ogre3D model and scene loader. Supports skeletal and vertex animation, scene loading, and materials. |
| src/xml        | Provides an XML im/exporter.                                                                         |
| src/jogg       | OGG/Vorbis loader to play .ogg sound files.                                                          |
| src/niftygui   | Support for custom Graphical User Interfaces.                                                        |
| src/blender    | Blender model importer                                                                               |
| src/networking | SpiderMonkey networking package                                                                      |
| src/terrain    | Terrain generation tools                                                                             |
| src/vr         | Virtual reality                                                                                      |

### Tests, Games and Tools

| Source Package | Description                                                                      |
|----------------|----------------------------------------------------------------------------------|
| src/test       | Small sample Applications that demo individual jME3 features. jme3_test-data.jar |
| src/test-data  | Data assets (jme3_test-data.jar) required by jme3_test samples.                  |
| src/tools      | Tools and programs that help you use jme3.                                       |

## Structure of lib directory

JME3 depends on the following JARs and native libraries in the `lib` directory. The JAR libraries must be on the classpath.

!!! note
    The jME3-**natives**.jar bundles contain the native libraries, those are necessary `.dll`, `.jnilib`, `lib`**`.so`** files. You do not need to manually include native libraries on the java.library.path! jME3 handles the extraction of natives automatically via the JAR bundles.

- lib/android:

  - android.jar

- lib/bullet:

  - android, jME3-bullet-natives-android.jar, jME3-bullet-natives.jar, jarcontent (natives)

    !!! note
        **Only one version of jme3-jbullet OR jme3-bullet with “natives” library can be used.**

- lib/jbullet:

  - asm-all.jar, jbullet.jar, stack-alloc.jar, vecmath.jar

- lib/jogg:

  - j-ogg-oggd.jar, j-ogg-vorbisd.jar

- lib/lwjgl:

  - jME3-lwjgl-natives.jar, jinput.jar, lwjgl.jar

- lib/niftygui:

  - nifty.jar, nifty-javadoc.jar, xmlpull-xpp3.jar, eventbus.jar

  - nifty-default-controls-javadoc.jar, nifty-default-controls.jar,

  - nifty-examples.jar, nifty-examples-javadoc.jar, nifty-style-black.jar

## Structure of jMonkeyEngine3 JARs

After the build is complete (in the `dist` directory), you see that the jMonkeyEngine library is split up over several JAR files. This allows for better separation of the parts for different operating systems, projects etc.

| JAR file                     | Purpose                                                                                             | External Dependence                                                   |
|------------------------------|-----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| dist/lib/jME3-core.jar       | Platform-independent core libraries (math, animation, scenegraph, Wavefront OBJ model support, etc) | None                                                                  |
| dist/lib/jME3-effects.jar    | Core jME3 effects (Water, SSAO etc)                                                                 | None                                                                  |
| dist/lib/jME3-desktop.jar    | Desktop PC only jME3 libraries                                                                      | None                                                                  |
| dist/lib/jME3-plugins.jar    | Basic import plugins (glTF models and j3o XML)                                                   | None                                                                  |
| dist/lib/glTF importer    | Blender model import plugin (Desktop only)                                                          | None                                                                  |
| dist/lib/jME3-networking.jar | “Spidermonkey” networking library                                                                   | None                                                                  |
| dist/lib/jME3-jogg.jar       | J-OGG audio plugin                                                                                  | j-ogg-vorbisd.jar, j-ogg-oggd.jar                                     |
| dist/lib/jME3-terrain.jar    | Terrain system                                                                                      | None                                                                  |
| dist/lib/jME3-jbullet.jar    | jBullet physics                                                                                     | jbullet.jar, vecmath.jar, stack-alloc.jar, asm-all-3.1.jar            |
| dist/lib/jME3-bullet.jar     | Bullet physics (only jBullet **or** Bullet can be used)                                             | jME3-bullet-natives.jar                                               |
| dist/lib/jME3-niftygui.jar   | NiftyGUI support                                                                                    | nifty.jar, nifty-default-controls.jar, eventbus.jar, xmlpull-xpp3.jar |
| dist/lib/jME3-lwjgl.jar      | LWJGL Desktop Renderer                                                                              | lwjgl.jar, jME3-lwjgl-natives.jar, jinput.jar                         |
| dist/lib/jME3-android.jar    | Android Renderer                                                                                    | Android system                                                        |

Optional:

- nifty-examples.jar

- jME3-testdata.jar

- nifty-style-black.jar (default nifty style)

## API Structure

For details see the [javadoc](https://javadoc.jmonkeyengine.org/3.9).

## Data File Types

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Path</th>
<th>File types</th>
<th>purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>/Common/MatDefs/*/</p></td>
<td><pre><code> .glsllib</code></pre></td>
<td><p>Standard ShaderLibs</p></td>
</tr>
<tr class="even">
<td><p>/Common/MatDefs/*/</p></td>
<td><pre><code> .j3md</code></pre></td>
<td><p>Standard Material Definitions</p></td>
</tr>
<tr class="odd">
<td><p>/Common/Materials/*/</p></td>
<td><pre><code> .j3m</code></pre></td>
<td><p>Standard Material</p></td>
</tr>
<tr class="even">
<td><p>/Interface/Fonts/</p></td>
<td><pre><code> .fnt + .png</code></pre></td>
<td><p>Standard Fonts</p></td>
</tr>
</tbody>
</table>

See also: [Supported Formats](features.md#supported-formats).
