# Assets

The `AssetManager` loads models, textures, sounds, fonts and other resources by asset key. With the [Initializer](getting-started.md), put shared game assets in `game-assets/src/main/assets`. Paths passed to the asset manager are relative to the resource root:

```java
Spatial model = assetManager.loadModel("Models/Robot/robot.glb");
Texture texture = assetManager.loadTexture("Textures/ground.png");
```

Asset keys are case-sensitive on many platforms. If a glTF references separate textures and buffers, keep their relative paths intact. An asset that works from an IDE but not a package often indicates a missing resource, an incorrect path, or a case mismatch.

The asset manager caches supported assets. Avoid loading a new copy every frame; load when needed and reuse resources where appropriate. See [Blender and glTF](gltf.md) for the recommended 3D pipeline and [AssetManager](https://javadoc.jmonkeyengine.org/com/jme3/asset/AssetManager.html) for loaders and locators.
