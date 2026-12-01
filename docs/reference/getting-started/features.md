# jMonkeyEngine features

jMonkeyEngine is a Java game engine for creating real-time 3D applications. Its scene graph, asset system, rendering, input and audio provide a foundation that you can extend with engine and community modules.

## Platforms and rendering

Create projects for desktop, Android and iOS with the [Initializer](../../getting-started.md). Available renderers and platform requirements depend on the target and selected backend. On desktop, jMonkeyEngine supports ANGLE and native OpenGL; see [Rendering and displays](../../rendering.md).

## Models, materials and lighting

Import glTF scenes and models, including supported animations and PBR materials. Combine direct lights with image-based environment lighting, shadows and post-processing. Start with [glTF models](../../gltf.md) and [PBR and environment lighting](../../pbr.md).

## Supported external file types

Use glTF (`.gltf` or `.glb`) for the recommended model workflow. The asset system also supports other formats through engine modules and loaders; see [3D models](../core/scene/3d_models.md) and the [asset manager](../core/asset/asset_manager.md). Common image and audio formats depend on the loaders and modules in your project.

## Animation, interaction and extensions

The engine provides animation, controls, input mappings, camera and terrain tools. Add a [physics module](../../physics.md), a [user-interface module](../../user-interface.md), networking or other [community modules](../../community-modules.md) as your project needs them. The optional [SDK](../sdk/sdk.md) provides additional tools.

See [requirements](requirements.md) and the [beginner tutorials](../tutorials/beginner/beginner.md) to get started.
