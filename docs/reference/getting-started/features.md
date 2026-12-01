# jMonkeyEngine 3.0 Feature Overview

See also: [requirements](requirements.md).

## Software Development Kit: jMonkeyEngine SDK

- [Creates jME3-ready Java projects](../sdk/project_creation.md)

  - Preconfigured classpath

  - Bundled with compatible JDK

  - [Asset Manager](../core/asset/asset_manager.md) for loading multi-media files and 3D models including asset name code completion

  - [Non-proprietary Ant build scripts](../sdk/default_build_script.md)

  - jME3-ready Javadoc popups, [sample code projects](../sdk/sample_code.md), and code snippet palette

- [Full-featured Java and XML code editor](../sdk/code_editor.md)

- [Plugins](../sdk/update_center.md)

  - [File Version Control](../sdk/version_control.md)

  - [Debugger and Profiler (optional)](../sdk/debugging_profiling_testing.md)

  - [Converters and Importers for game assets (3D models etc)](../sdk/model_loader_and_viewer.md)

  - [3D Scene Viewer and Scene Composer](../sdk/scene_composer.md)

  - [Material editor](../sdk/material_editing.md)

  - Shader Node editor

  - [Terrain generation, painting, and editing](../sdk/terrain_editor.md)

  - [Custom font creator](../sdk/plugin/fonts.md)

  - [Procedural texture creator (NeoTexture)](../sdk/neotexture.md)

  - [Level of Detail (LOD) generator](../core/scene/control/level_of_detail.md)

  - […​ and much more…​](../sdk/sdk.md)

- [Deployment](../sdk/application_deployment.md)

  - Generates desktop executables for Win, Mac, Linux

  - Generates mobile executables for [Android](../sdk/android.md), iOS support is in the works.

  - Generates JNLP WebStart and Java Browser Applets

- [Based on the NetBeans Platform](../sdk/whynoteclipse.md)

  - Supports all NetBeans IDE plugins

## Physics

- [Bullet physics binding](../physics/physics.md)

  - [Physical characters](../physics/control/walking_character.md)

  - [Physical joints and hinges](../physics/joint/hinges_and_joints.md)

  - [Ray-cast vehicle](../physics/control/vehicles.md)

  - [Ragdoll physics](../physics/control/ragdoll.md)

- [Multi-threaded physics](../physics/bullet_multithreading.md)

- [Mesh-accurate collision shapes](../physics/physics.md#create-a-collisionshape)

## Supported Formats

### jMonkeyEngine3 File Formats

<table>
<colgroup>
<col style="width: 15%" />
<col style="width: 60%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>Suffix</th>
<th>Usage</th>
<th>Learn more</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code>.j3o</code></pre></td>
<td><p>Binary 3D model or scene. At the latest from the Beta release of your game on, you should convert all models to .j3o format.<br />
During alpha and earlier development phases (when models still change a lot) you can alternatively load GLTF/OBJ models directly.</p></td>
<td><p><a href="../../sdk/model_loader_and_viewer/">Model Loader and Viewer</a></p></td>
</tr>
<tr class="even">
<td><pre><code>.j3m</code></pre></td>
<td><p>A custom Material. You can create a .j3m file to store a Material configuration for a Geometry (e.g. 3D model).</p></td>
<td><p><a href="../../core/material/materials_overview/">Materials Overview</a><br />
<a href="../../sdk/material_editing/">Material Editing</a></p></td>
</tr>
<tr class="odd">
<td><pre><code>.j3md</code></pre></td>
<td><p>A Material definition. These are pre-defined templates for shader-based Materials.<br />
Each custom .j3m Material is based on a material definition. Advanced users can create their own material definitions.</p></td>
<td><p><a href="../../core/material/materials_overview/">Materials Overview</a></p></td>
</tr>
<tr class="even">
<td><pre><code>.j3f</code></pre></td>
<td><p>A custom post-processor filter configuration. You can create a .j3f file to store a FilterPostProcessor with a set of preconfigured filters.</p></td>
<td><p><a href="../../sdk/filters/">Filters</a><br />
<a href="../../core/effect/effects_overview/">Effects Overview</a></p></td>
</tr>
</tbody>
</table>

### Supported External File Types

<table>
<colgroup>
<col style="width: 40%" />
<col style="width: 15%" />
<col style="width: 45%" />
</colgroup>
<thead>
<tr class="header">
<th>File Suffix</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><pre><code>.mesh.xml, .meshxml, .scene</code></pre></td>
<td><p>3D model</p></td>
<td><p>Ogre Mesh XML <strong>(soon to be discontinued)</strong><br />
see:</p>
<ul>
<li><p><a href="https://wiki.jmonkeyengine.org/docs/3.9/tutorials/how-to/modeling/blender/blender_ogre_export.html">Exporting Models as glTF meshes from Blender</a></p></li>
<li><p><a href="https://wiki.jmonkeyengine.org/docs/3.9/tutorials/how-to/modeling/blender/blender_ogre_compatibility.html">Ogre Compatibility</a></p></li>
</ul>
<p>Converting to j3o:</p>
<ul>
<li><p><a href="../../sdk/model_loader_and_viewer/">SDK convert</a></p></li>
<li><p><a href="https://javadoc.jmonkeyengine.org/3.9/com/jme3/export/binary/BinaryExporter.html">BinaryExporter</a></p></li>
</ul></td>
</tr>
<tr class="even">
<td><pre><code>.obj, .mtl</code></pre></td>
<td><p>3D model</p></td>
<td><p>Wavefront<br />
Converting to j3o:</p>
<ul>
<li><p><a href="../../sdk/model_loader_and_viewer/">SDK convert</a></p></li>
<li><p><a href="https://javadoc.jmonkeyengine.org/3.9/com/jme3/export/binary/BinaryExporter.html">BinaryExporter</a></p></li>
</ul></td>
</tr>
<tr class="odd">
<td><pre><code>.xbuf</code></pre></td>
<td><p>3D model</p></td>
<td><p>Blender version 2.74<br />
See:</p>
<ul>
<li><p><a href="https://hub.jmonkeyengine.org/t/xbuf-format-a-developer-friendly-game-exchange-format-for-3d-data/31130">.xbuf</a> forum post.</p></li>
</ul>
<p>Converting to j3o:</p>
<ul>
<li><p><a href="../../sdk/model_loader_and_viewer/">SDK convert</a></p></li>
<li><p><a href="https://javadoc.jmonkeyengine.org/3.9/com/jme3/export/binary/BinaryExporter.html">BinaryExporter</a></p></li>
</ul></td>
</tr>
<tr class="even">
<td><pre><code>.fbx</code></pre></td>
<td><p>3D model</p></td>
<td><p>Filmbox<br />
See:</p>
<ul>
<li><p><a href="https://hub.jmonkeyengine.org/t/fbx-importer/30309">Fbx importer</a> forum post.</p></li>
</ul>
<p>Converting to j3o:</p>
<ul>
<li><p><a href="../../sdk/model_loader_and_viewer/">SDK convert</a></p></li>
<li><p><a href="https://javadoc.jmonkeyengine.org/3.9/com/jme3/export/binary/BinaryExporter.html">BinaryExporter</a></p></li>
</ul></td>
</tr>
<tr class="odd">
<td><pre><code>.gltf, .bin, .glb, custom extensions</code></pre></td>
<td><p>3D model</p></td>
<td><p>Blender version 2.78c onward,<br />
See:</p>
<ul>
<li><p><a href="https://hub.jmonkeyengine.org/t/jme-gltf-support/39174">gltf</a> forum post</p></li>
<li><p><a href="../../tutorials/how-to/modeling/blender/blender_gltf/">Exporting Models as GlTF meshes from Blender</a></p></li>
</ul>
<p>Converting to j3o:</p>
<ul>
<li><p><a href="https://hub.jmonkeyengine.org/t/jmeconvert-tool/41831">JmeConvert tool</a></p></li>
<li><p><a href="../../sdk/model_loader_and_viewer/">SDK convert</a></p></li>
<li><p><a href="https://javadoc.jmonkeyengine.org/3.9/com/jme3/export/binary/BinaryExporter.html">BinaryExporter</a></p></li>
</ul></td>
</tr>
<tr class="even">
<td><pre><code>.jpg, .png, .gif</code></pre></td>
<td><p>image</p></td>
<td><p>Textures, icons</p></td>
</tr>
<tr class="odd">
<td><pre><code>.dds</code></pre></td>
<td><p>image</p></td>
<td><p>Direct Draw Surface texture</p></td>
</tr>
<tr class="even">
<td><pre><code>.hdr</code></pre></td>
<td><p>image</p></td>
<td><p>High Dynamic Range texture</p></td>
</tr>
<tr class="odd">
<td><pre><code>.tga</code></pre></td>
<td><p>image</p></td>
<td><p>Targa Image File texture</p></td>
</tr>
<tr class="even">
<td><pre><code>.pfm</code></pre></td>
<td><p>image</p></td>
<td><p>Portable Float Map texture</p></td>
</tr>
<tr class="odd">
<td><pre><code>.bmp</code></pre></td>
<td><p>image</p></td>
<td><p>Bitmap texture</p></td>
</tr>
<tr class="even">
<td><pre><code>.ani, .cur, .ico</code></pre></td>
<td><p>image</p></td>
<td><p>Windows Cursor, static or animated.</p></td>
</tr>
<tr class="odd">
<td><pre><code>.fnt</code></pre></td>
<td><p>bitmap font</p></td>
<td><p>AngelCode font for GUI and HUD</p></td>
</tr>
<tr class="even">
<td><pre><code>.wav</code></pre></td>
<td><p>audio</p></td>
<td><p>Wave music and sounds</p></td>
</tr>
<tr class="odd">
<td><pre><code>.ogg</code></pre></td>
<td><p>audio</p></td>
<td><p>OGG Vorbis music and sounds</p></td>
</tr>
</tbody>
</table>

## Shaders

- GLSL support

- Shader libraries

- Shader permutations

- [Shader Nodes](../core/shader/jme3_shadernodes.md)

## Material Lighting

- Per-pixel lighting

- Multi-pass lighting

- Phong Lighting

  - Diffuse Map

  - Alpha Map

  - Glow Map

  - Specular Map

  - Normal Map, Parallax Map (a.k.a. bump mapping)

- Tangent shading

- Reflection

## Material Textures

- Texturing

  - material colors (ambient, diffuse, specular/shininess, glow),

  - color map, light map,

  - transparency, translucency, alpha map, alpha testing with falloff threshold,

  - sphere map, cube map,

  - texture scale,

  - wireframe

  - color ramp texture

- Multi-texturing through shaders

- UV textures

- Splat textures, Phong lit or unshaded, supports diffuse and normal maps

## Asset System

- Asset importing

  - Animation

  - Meshes

  - Textures

  - Scenes

  - Materials

  - Shaders

- Multi-threaded asset loading via HTTP

- Loading scenes from .ZIP files

- Shareable AssetPacks

## Special Effects

- [Particles: Smoke, fire, explosions, etc](../core/effect/particle_emitters.md)

- [Post processing / 2D Filter Effects](../core/effect/effects_overview.md)

  - Reflective Water

  - Shadow mapping

  - High Dynamic Range rendering

  - Screen Space Ambient Occlusion

  - Light Scattering

  - Cartoon Effect

  - Fog

  - Bloom

  - Depth of Field Blur

## Terrain

- [Geomipmapped heightmap terrain](../core/terrain/terrain.md)

- [Ogre Compatibility](https://wiki.jmonkeyengine.org/docs/3.9/tutorials/how-to/modeling/blender/blender_ogre_compatibility.html)

- [SkyBox and SkyDome](../core/util/sky.md)

- Terrain lighting

## GUI / HUD

- [Orthogonal (Billboard) node](../core/ui/hud.md)

- [Nifty GUI integration](../core/gui/nifty_gui.md)

## Miscellaneous

- [Application States](../core/app/state/application_states.md) and [Controls](../core/scene/control/custom_controls.md) to implement [game logic](../core/app/update_loop.md)

- [Cinematics and motion paths](../core/cinematic/cinematics.md)

- [Camera System](../core/renderer/camera.md)

  - Normal or parallel view

  - Multiple views

- Swing canvas (e.g. for Applets)

- [Input handling](../core/input/input_handling.md)

  - Mouse, keyboard, joystick

  - [Combo moves](../core/input/combo_moves.md)

## Networking

- [SpiderMonkey API](../networking/networking.md)
