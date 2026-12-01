# Meshes and geometry

A mesh contains the vertex and index data that describes a shape. A `Geometry` combines a mesh with a material and can be attached to the scene graph. Most game assets should be authored in a 3D tool and imported as [glTF](gltf.md), but built-in shapes are convenient for prototypes and debugging.

```java
Mesh mesh = new Box(1, 1, 1); // half-extents along X, Y and Z
Geometry cube = new Geometry("Cube", mesh);
Material material = new Material(assetManager, "Common/MatDefs/Misc/Unshaded.j3md");
material.setColor("Color", ColorRGBA.Yellow);
cube.setMaterial(material);
rootNode.attachChild(cube);
```

A material is required for visible geometry. Use a `Node` to group multiple geometries and move them together. Meshes can be shared by more than one geometry, which saves memory, but changes to shared mesh data affect every geometry that uses it. Cloning a spatial is useful for repeated objects; check which resources its controls and materials share before modifying them.

For generated geometry, mesh buffers contain positions and may include normals, texture coordinates, tangents and indices. Normal mapping requires suitable tangents. The earlier [custom mesh guide](https://wiki.jmonkeyengine.org/docs/3.9/core/scene/custom_meshes.html) contains a worked example; check APIs against your version.
