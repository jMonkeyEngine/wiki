# Traverse the SceneGraph

You can run a search across the whole scene graph and search for individual Spatials (`Node` and `Geometry`) by custom criteria, such as the Spatial’s name, or the Spatial’s class, or the Spatial’s user data, or Spatial’s Controls. You do this when you want modify the found nodes (move them, call a method, etc) but you don’t have a local variable for them.

## Example Use Cases

**Example 1:**

1.  You have created a procedural scene with lots of dynamically generated elements.

2.  You want to find individual Spatials under ever-changing conditions and modify their state.

**Example 2:**

1.  You created a mostly static scene in the jMonkeyEngine SDK and exported it as .j3o file.  
    The scene also contains interactive objects, for example a particle emitter, spatials with user data, or spatials with custom controls.

2.  You load the .j3o scene using the assetManager.

3.  You want to interact with one of the loaded interactive scene elements in your Java code.  
    For example, you want to call `emitAllParticles()` on the particle emitter. Or you want to find all NPC’s Geometries with a custom CivilianControl, and call the CivilianControl method that makes them start acting their role.

In this case, you can use a SceneGraphVisitorAdapter to identify and access the Spatials in question.

## Code Sample

For each search, you create a `com.jme3.scene.SceneGraphVisitor` that defines your search criteria and what you want to do with the found Spatials. Then you call the `depthFirstTraversal(visitor)` or `breadthFirstTraversal(visitor)` method of the Spatial (e.g. the rootNode, or better, a subnode) to start the search.

```java
SceneGraphVisitor visitor = new SceneGraphVisitor() {

  @Override
  public void visit(Spatial spatial) {
    // search criterion can be control class:
    MyControl control = spatial.getControl(MyControl.class);
    if (control != null) {
      // you have access to any method, e.g. name.
      System.out.println("Instance of " + control.getClass().getName()
                       + " found for " + spatial.getName());
    }
  }

};

// Now scan the tree either depth first...
rootNode.depthFirstTraversal(visitor);
// ... or scan it breadth first.
rootNode.breadthFirstTraversal(visitor);
```

Which of the two methods is faster depends on how you designed the scengraph, and what tree element you are looking for. The provided traversal methods visit the selected subtree; the callback shown here does not stop traversal early. Choose an order that suits the operation, and profile when the subtree is large.

Traversal order matters: the default depth-first traversal is post-order, whereas breadth-first visits parents before descendants. A depth-first overload also accepts a traversal mode. If you want to modify user data that is inherited from the parent node (e.g. transformations), the order of application is important, because the side-effects add up.

You can use the SceneGraphVisitorAdapter class to scan separately for Geometry and Nodes.

## See Also

- [The Scene Graph](../../tutorials/concepts/the_scene_graph.md)

- [Spatial](spatial.md)
