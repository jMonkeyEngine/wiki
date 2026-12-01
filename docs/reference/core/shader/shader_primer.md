# Getting Started with Shaders

A shader program determines how geometry is transformed and how its pixels are shaded. In jMonkeyEngine, a material definition (`.j3md`) connects shader programs, parameters and rendering techniques; a `Material` supplies parameter values to a geometry.

## A practical workflow

1. Start with an existing material definition and identify the effect you need. For standard physically based materials, use [PBR](../../../pbr.md).
2. For a custom effect, create a material definition with vertex and fragment shaders. Declare the parameters that the application will set.
3. Assign the material to a geometry and test with a simple mesh and controlled lighting.
4. Inspect shader compilation messages when a material does not render, and check the capabilities of your target renderer.

A vertex shader processes vertices; a fragment shader computes fragment output. For animation, pass a time or other application-controlled parameter to the material and use it in the shader. For a dissolve effect, compare a texture or procedural value with a threshold and choose an appropriate transparency or discard strategy.

See [Shaders and jMonkeyEngine](jme3_shaders.md), [shader nodes](jme3_shadernodes.md), and [material definitions](../material/material_definitions.md) for the actual file structure and examples.
