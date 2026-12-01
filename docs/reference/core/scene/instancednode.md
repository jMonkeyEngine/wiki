# InstancedNode

An `InstancedNode` can reduce draw calls for compatible geometries that share a mesh and material. Instancing does not itself reduce the triangles drawn for each visible instance; measure results on the target renderer.

Example:

```java
InstancedNode instancedNode = new InstancedNode("instances");

Geometry geometry = new Geometry("randomGeom", mesh);
geometry.setLocalTranslation(2, 0, 0);

Geometry geometry2 = new Geometry("randomGeom2", mesh);
geometry2.setLocalTranslation(-2, 0, 0);

Material material = new Material(assetManager, "Common/MatDefs/Misc/Unshaded.j3md");
material.setBoolean("UseInstancing", true);
geometry.setMaterial(material);
geometry2.setMaterial(material);

instancedNode.attachChild(geometry);
instancedNode.attachChild(geometry2);

instancedNode.instance();
rootNode.attachChild(instancedNode);
```

The important rows in the snippet that differs from a normal implementation are:

```java
material.setBoolean("UseInstancing", true);
```

and

```java
instancedNode.instance();
```

You can update instance transforms after instancing. If you add more eligible geometries later, call `instance()` again to group them. Check the renderer and material support on the target device.

## See also

<https://wiki.jmonkeyengine.org/docs/3.4/tutorials/concepts/optimization.html>

<https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-core/src/main/java/com/jme3/scene/BatchNode.java>

<https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/scene/instancing/TestInstanceNode.java>
