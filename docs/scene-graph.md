# The scene graph

The scene graph organizes the objects in a scene as a tree. A `Spatial` can be a `Node`, which groups children, or a `Geometry`, which combines a mesh and material. A child inherits its parent's transform. `rootNode` is the starting point for the 3D scene; `guiNode` is used for screen-space content.

```java
Node player = new Node("player");
Spatial model = assetManager.loadModel("Models/Character/character.glb");
player.attachChild(model);
rootNode.attachChild(player);
player.setLocalTranslation(0, 0, 5);
```

![Scene graph hierarchy](assets/scene-graph.png)

Move, rotate or scale the parent to transform the group. Use local transforms relative to the parent and world transforms when you need the resulting scene-space position. A spatial has at most one parent; detach or reattach it when reorganizing the scene.

Use a `Control` to give a spatial reusable behavior, such as animation or a game-specific update. Use `setUserData` and `getUserData` for small pieces of metadata; keep larger game state in your own classes. Make scene changes on the render thread; use `Application.enqueue` to schedule changes from another thread.

See [Spatial](https://javadoc.jmonkeyengine.org/com/jme3/scene/Spatial.html), [Node](https://javadoc.jmonkeyengine.org/com/jme3/scene/Node.html), and [Geometry](https://javadoc.jmonkeyengine.org/com/jme3/scene/Geometry.html).

## Finding and cloning objects

Name meaningful nodes in your glTF scene so game code can find them with `Node.getChild(name)` when appropriate. Treat imported hierarchy and names as part of the asset contract: validate them rather than assuming they always exist. A cloned spatial has its own transform, but some underlying data may be shared; check the clone behavior of materials, meshes and controls before mutating shared resources.
