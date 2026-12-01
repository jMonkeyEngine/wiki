# Spatial

This is an introduction to the concept of Spatials, the elements of the 3D scene graph. The scene graph is a data structure that manages all objects in your 3D world. For example, the scene graph keeps track of the 3D models that you load and position. When you extend a Java class from com.jme3.app.SimpleApplication, you automatically inherit the scene graph and its rootNode.

The rootNode is the central element of the scene graph. Even if the scene graph is empty, it always contains at least the rootNode. We *attach* Spatials to the rootNode. Attached Spatials are always in a *parent-child relationship*. Every time you attach a Spatial to something, it is implicitly detached from its previous parent. A Spatial can have only one parent. A Node can have several child Spatials; a Geometry is a leaf.

If you think you need to understand the scene graph concept better, please read [Scenegraph for dummies](../../tutorials/concepts/scenegraph_for_dummies.md) first.

## Node versus Geometry

In your Java code, a Spatial is either an instance of `com.jme3.scene.Node` or a `com.jme3.scene.Geometry` instance. You use the two types of Spatials for different purposes:

<img src="../../../../reference-assets/tutorials/_images/concepts/scene-graph.png" alt="scene-graph.png" />

<table>
<colgroup>
<col style="width: 10%" />
<col style="width: 45%" />
<col style="width: 45%" />
</colgroup>
<thead>
<tr class="header">
<th></th>
<th colspan="2">com.jme3.scene.Spatial</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Purpose:</p></td>
<td colspan="2"><p>A Spatial is an abstract data structure that stores user data and transformations (= translation, rotation, scale) of elements of the 3D scene graph. Spatials can be saved and loaded using the <a href="../../asset/asset_manager/">Asset Manager</a>.</p></td>
</tr>
<tr class="even">
<td></td>
<td><p>com.jme3.scene.Geometry</p></td>
<td><p>com.jme3.scene.Node</p></td>
</tr>
<tr class="odd">
<td><p>Visibility:</p></td>
<td><p>A Geometry represents a <strong>visible</strong> 3D object in the scene graph.</p></td>
<td><p>A Node is an <strong>invisible “handle”</strong> for a group of Spatials in the scene graph.</p></td>
</tr>
<tr class="even">
<td><p>Purpose:</p></td>
<td><p>Use Geometries to represent an object’s <strong>look</strong>: Every Geometry contains a polygon mesh and a material, specifying its shape, color, texture, and opacity/transparency.<br />
You attach Geometries to Nodes.</p></td>
<td><p>Use Nodes to <strong>structure and group</strong> Geometries and other Nodes. A Node can have at most one parent, and each node can have zero or more children (Nodes or Geometries) attached to itself.<br />
<strong>When you transform (move, rotate, etc) a parent node, all its children are transformed (moved, rotated, etc).</strong></p></td>
</tr>
<tr class="odd">
<td><p>Content:</p></td>
<td><p>Transformations; custom user data;<br />
mesh and material;</p></td>
<td><p>Transformations; custom user data;<br />
no mesh, no material.</p></td>
</tr>
<tr class="even">
<td><p>Examples:</p></td>
<td><p>Box, sphere, player, building, terrain, vehicle, missiles, NPCs, etc…</p></td>
<td><p>rootNode, guiNode, audioNode, a custom grouping node such as vehicleNode or shipNode with passengers attached, etc.</p></td>
</tr>
</tbody>
</table>

!!! important
    You never create a Spatial with ~~`Spatial s = new Spatial();`~~! A Spatial is an abstract concept, like a mammal (there is no actual creature called “mammal” walking around here). You create either a com.jme3.scene.Node or com.jme3.scene.Geometry instance. Some methods, however, require a `Spatial` type as argument: This is because they are able to accept both Nodes and Geometries as arguments. A Node or Geometry can be passed as a Spatial without an explicit cast.

### Mesh

The polygon [Mesh](mesh.md) inside a Geometry can be one of three things:

- **Shapes:** The simplest type of Meshes are jME’s default [Shape](shape/shape.md)s such as cubes and spheres. You can use several Shapes to build complex Geometries. Shapes are built-in and can be created without using the AssetManager.

- **3D Models:** [3D models and scenes](3d_models.md) are also made up of meshes, but are more complex than Shapes. You create Models and Scenes in external 3D Mesh Editors and export them as glTF or Wavefront OBJ. Use the [Asset Manager](../asset/asset_manager.md) to load models into a your jME3 game.

- **Custom Meshes:** Advanced users can create [Custom Meshes](custom_meshes.md) programmatically.

## What is a Clone?

A cloned spatial has its own transform. A regular `Geometry.clone()` generally shares the mesh with the original, although software-animated meshes have special handling; material sharing depends on the cloning method and its options. If you change shared mesh data, all users of that mesh may be affected. Use an appropriate deep clone or create independent mesh data when necessary.

`AssetManager.loadModel()` uses the asset system's caching and cloning behavior. Do not assume all animated models use one particular copying strategy: check the control, mesh and material ownership for the assets you use, and test modifications to independently animated instances. See [AssetManager](../asset/asset_manager.md) and [Custom Controls](control/custom_controls.md).

!!! note
    “Box” worlds are not made up of statically cloned `Box()` shapes, this would still be too slow for large worlds. To learn how to make real fast box worlds, search the web for *voxelization* techniques.

## How to Add Fields and Methods to a Spatial

You can store supported user data values on Nodes and Geometries and attach Controls that provide behavior. This is very useful for maintaining information about a game element, such as health, budget, ammunition, inventory, equipment, etc for players, or landmark locations for terrains, and much more.

!!! important
    You want to add custom accessor methods to a spatial? Do not extend `Node` or `Geometry`, use <a href="../control/custom_controls/" class="xref page">Custom Controls</a> instead. You want to add custom fields to a spatial? Do not extend `Node` or `Geometry`, use the built-in `setUserData()` method instead. Where ever the Spatial is accessible, you can easily access the object’s class fields (user data) and accessors (control methods) this way.

This first example adds an integer field named `health` to the Spatial `playerNode`, and initializes it to 100.

```java
playerNode.setUserData("health", 100);
```

The second example adds a set of custom accessor methods to the player object. You create a [custom PlayerControl() class](control/custom_controls.md) and you add this control to the Spatial:

```java
playerNode.addControl(new PlayerControl());
```

In your PlayerControl() class, you define custom methods that set and get your user data in the `spatial` object. For example, the control could add accessors that set and get the player’s health:

```java
public int getHealth() {
  return (Integer)spatial.getUserData("health");
}
public void setHealth(int h) {
  spatial.setUserData("health",h);
}
```

Elsewhere in your code, you can access this data wherever you have access to the Spatial `playerNode`.

```java
health = playerNode.getControl(PlayerControl.class).getHealth();
...
playerNode.getControl(PlayerControl.class).setHealth(99);
```

- You can add as many data objects (of String, Boolean, Integer, Float, Array types) to a Spatial as you want. Just make sure to label them with unique case-sensitive strings (`health`, `Inventory`, `equipment`, etc).

- The saved data can even be a custom Java object if you make the custom Java class [implement the Savable interface](../export/save_and_load.md#custom-savable-class)!

- When you save a Spatial as a .j3o file, the custom data is saved, too, and all Savables are restored the next time you load the .j3o!

This is how you list all data keys that are already defined for one Spatial:

```java
for(String key : spatial.getUserDataKeys()){
    System.out.println(spatial.getName()+"'s keys: "+key);
}
```

## How to Access a Named Sub-Mesh

Often after you load a scene or model, you need to access a part of it as an individual Geometry in the scene graph. Maybe you want to swap a character’s weapon, or you want to play a door-opening animation. First you need to know the unique name of the sub-mesh.

1.  Open the model in a 3D mesh editor, or in the jMonkeyEngine SDK’s Scene Composer.

2.  Find out the existing names of sub-meshes in the model.

3.  Assign unique names to sub-meshes in the model if necessary.

In the following example, the Node `house` is the loaded model. The sub-meshes in the Node are called its children. The String, here `door 12`, is the name of the mesh that you are searching.

```java
Geometry submesh = (Geometry) houseScene.getChild("door 12");
```

## What is Culling?

There are two types of culling: Face culling, and view frustum culling.

**Face culling** means not drawing certain polygons of a mesh. Face culling behaviour is a property of the material.

Usage: The “inside” of a mesh (the so called backface) is typically never visible to the player, and as an optimization, the `Back` mode skips calculating all backfaces by default. Activating the `Off` or `Front` modes can be useful when you are debugging [custom meshes](custom_meshes.md) and try to identify accidental inside-out faces.

You can switch the com.jme3.material.RenderState.FaceCullMode to either:

- `FaceCullMode.Back` (default) – Only the frontsides of a mesh are drawn. Backface culling is the default behaviour.

- `FaceCullMode.Front` – Only the backsides of a mesh are drawn. A mesh with frontface culling will most likely be invisible. Used for debugging “inside-out” custom meshes.

- `FaceCullMode.FrontAndBack` – Use this to make a mesh temporarily invisible.

- `FaceCullMode.Off` – Every side of the mesh is drawn. Looks normal, but slows down large scenes.

Example:

```java
material.getAdditionalRenderState().setFaceCullMode(FaceCullMode.FrontAndBack);
```

**View frustum culling** refers to not drawing (and not even calculating) certain whole models in the scene. At any given moment, half of the scene is behind the player and out of sight anyway. View-frustum culling avoids submitting out-of-view geometry for rendering. It does not generally stop logical updates or Controls on that spatial.

Frustum culling is normally handled by the engine. New spatials use `CullHint.Inherit`; at a root without an explicit hint the effective default is `CullHint.Dynamic`. Optionally, you can manually control whether the engine culls individual spatials (and children) from the scene graph:

- `CullHint.Dynamic` – Use normal view-frustum culling.

- `CullHint.Never` – Calculate and draw everything always (even if it does not end up on the user’s screen because it’s out of sight). Slower, but can be used while debugging custom meshes.

- `CullHint.Always` – The whole spatial is culled and is not visible. A fast way to hide a Spatial temporarily. Culling a Spatial is faster then detaching it, but it uses more memory.

- `CullHint.Inherit` – Default on new spatials; inherit the parent hint, or use Dynamic at a root.

Example:

```java
spatial.setCullHint(CullHint.Never); // always drawn
```

## See also

- [Optimization](../../tutorials/concepts/optimization.md) – The GeometryBatchFactory class batches several Geometries into meshes with each their own texture.

- [Traverse SceneGraph](traverse_scenegraph.md) – Find any Node or Geometry in the scenegraph.
