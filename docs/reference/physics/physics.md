# Physics: Gravity, Collisions, Forces

A physics simulation is used in games and applications where objects are exposed to physical forces: Think of games like pool billiard and car racing simulators. Massive objects are pulled by gravity, forces cause objects to gain momentum, friction slows them down, solid objects collide and bounce off one another, etc. Action and Adventure games also make use of physics to implement solid obstacles, falling, and jumping.

jMonkeyEngine provides a `jme3-jbullet` module for Java Bullet physics, with APIs in `com.jme3.bullet`. Add it to the project before using the examples below. Other [physics modules](../../physics.md), including Minie, offer different implementations and platform support. This article focuses mostly on `RigidBodyControl`.

If you are looking for info on how to respond to physics events such as collisions, read about [Physics Listeners](collision/physics_listeners.md).

## Technical Overview

The jBullet integration exposes rigid bodies, joints and collision shapes using jMonkeyEngine math types such as `Vector3f` and `Quaternion`. The available features and collision-shape support depend on the selected physics module; test the shapes and platforms your project uses.

The PhysicsSpace object is the central object in bullet and all objects have to be added to it so they are physics-enabled. You can create multiple physics spaces as well to have multiple independent physics simulations or to run simulations in the background that you step at a different pace. You can also create a Bullet PhysicsSpace in jME3 with a `com.jme3.bullet.BulletAppState` which runs a PhysicsSpace along the update loop, which is the easiest way to instantiate a physics space. It can be run in a mode where it runs in parallel to rendering, yet syncs to the update loop so you can apply physics changes safely during the update() calls of Controls and SimpleApplication.

The base bullet objects are also available as simple to use controls that can be attached to spatials to directly control these by physics forces and influences. The RigidBodyControl for example includes a simple constructor that automatically creates a hull collision shape or a mesh collision shape based on the given input mass and the mesh of the spatial it is attached to. This makes enabling physics on a Geometry as simple as `spatial.addControl(new RigidBodyControl(1))`;

Due to some differences in how bullet and jME handle the scene and other objects relations there is some things to remember about the controls implementation:

- The collision shape is not automatically updated when the spatial mesh changes

  - You can update it by reattaching the control or by using the CollisionShapeFactory yourself.

- In bullet the scale parameter is on the collision shape (which equals the mesh in jME3) and not on the RigidBody so you cannot scale a collision shape without scaling any other RigidBody with reference of it

  - Note that you should share collision shapes in general and that j3o files loaded from file do that as well when instantiated twice so this is something to consider.

- **Physics objects remain in the physics space when their spatials are detached from the scene graph!**

  - Use PhysicsSpace.remove(physicsObject) or simply physicsControl.setEnabled(false); to remove them from the PhysicsSpace

- If you apply forces to the physics object in an update() call they might not get applied because internally bullet still runs at 60fps while your app might run at 120.

  - You can use the PhysicsTickListener interface and register with the physics space and use the preTick() method to be sure that you actually apply the force in the right moment.

  - Reading values from the physics objects in the update loop should always yield correct values but they might not change over several frames due to the same reason.

- Reading or writing from the physics objects during the render phase is not recommended as this is when the physics space is stepped and would cause data corruption. This is why the debug display does not work properly in a threaded BulletAppState

- Bullet always uses world coordinates, there is no such concept as nodes so the object will be moved into a world location with no regard to its parent spatial.

  - You can configure this behavior using the setApplyPhysicsLocal() method on physics controls but remember the physics space still runs in world coordinates so you can visually detach things that will actually still collide in the physics space.

  - To use the local applying to simulate e.g. the internal physics system of a train passing by, simply create another BulletAppState and add all models with physics controls in local mode to a node. When you move the node the physics will happen all the same but the objects will move along with the node.

When you use this physics simulation, values correspond to the following units:

- 1 length unit (1.0f) equals 1 meter,

- 1 weight unit (1.0f) equals 1 kilogram,

- most torque and rotation values are expressed in radians.

Bullet physics runs internally at 60fps by default. This rate is not dependent on the actual framerate and it does not lock the framerate at 60fps. Instead, when the actual fps is higher than the physics framerate the system will display interpolated positions for the physics objects. When the framerate is lower than the physics framerate, the physics space will be stepped multiple times per frame to make up for the missing calculations.

Internally, the updating and syncing of the actual physics objects in the BulletAppState happens in the following way:

1.  collision callbacks (`BulletAppState.update()`)

2.  user update (`simpleUpdate` in main loop, `update()` in Controls and AppStates)

3.  physics to scenegraph syncing and applying (`updateLogicalState()`)

4.  stepping physics (before or in parallel to `Application.render()`)

## Sample Code

Full code samples are here:

- [TestBrickWall.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/bullet/TestBrickWall.java)

- [TestQ3.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/bullet/TestQ3.java)

- [TestSimplePhysics.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/bullet/TestSimplePhysics.java)

- [TestWalkingChar.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/bullet/TestWalkingChar.java)

## Physics Application

A short overview of how to write a jME application with Physics capabilities:

Do the following once per application to gain access to the `physicsSpace` object:

1.  Make your application extend `com.jme3.app.SimpleApplication`.

2.  Create a BulletAppState field:

    ```java
    private BulletAppState bulletAppState;
    ```

3.  Initialize your bulletAppState and attach it to the state manager:

    ```java
    public void simpleInitApp() {
        bulletAppState = new BulletAppState();
        stateManager.attach(bulletAppState);
    }
    ```

!!! tip
    In your application, you can always access the `BulletAppState` via the ApplicationStateManager:

    ```java
    BulletAppState bas = app.getStateManager().getState(BulletAppState.class);
    ```

For each Spatial that you want to be physical:

1.  Create a CollisionShape.

2.  Create the PhysicsControl from the CollisionShape and a mass value.

3.  Add the PhysicsControl to its Spatial.

4.  Add the PhysicsControl to the PhysicsSpace.

5.  Attach the Spatial to the rootNode (as usual).

6.  (Optional) Implement the `PhysicsCollisionListener` interface to respond to `PhysicsCollisionEvent`s.

Let’s look at the details:

## Create a CollisionShape

A CollisionShape is a simplified shape for which physics are easier to calculate than for the true shape of the model. This simplification approach speeds up the simulation greatly.

Before you can create a Physics Control, you must create a CollisionShape from the `com.jme3.bullet.collision.shapes` package. (Read the tip under “Physics Controls Code Samples” on how to use default CollisionShapes for Boxes and Spheres.)

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 40%" />
<col style="width: 35%" />
</colgroup>
<thead>
<tr class="header">
<th>Non-Mesh CollisionShape</th>
<th>Usage</th>
<th>Examples</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>BoxCollisionShape()</p></td>
<td><p>Box-shaped behaviour, does not roll.</p></td>
<td><p>Oblong or cubic objects like bricks, crates, furniture.</p></td>
</tr>
<tr class="even">
<td><p>SphereCollisionShape()</p></td>
<td><p>Spherical behaviour, can roll.</p></td>
<td><p>Compact objects like apples, soccer balls, cannon balls, compact spaceships.</p></td>
</tr>
<tr class="odd">
<td><p>CylinderCollisionShape()</p></td>
<td><p>Tube-shaped and disc-shaped behaviour, can roll on one side.</p></td>
<td><p>Oblong objects like pillars.<br />
Disc-shaped objects like wheels, plates.</p></td>
</tr>
<tr class="even">
<td><p>CompoundCollisionShape()</p></td>
<td><p>A CompoundCollisionShape allows custom combinations of shapes. Use the <code>addChildShape()</code> method on the compound object to add other shapes to it and position them relative to one another.</p></td>
<td><p>A car with wheels (1 box + 4 cylinders), etc.</p></td>
</tr>
<tr class="odd">
<td><p>CapsuleCollisionShape()</p></td>
<td><p>A built-in compound shape of a vertical cylinder with one sphere at the top and one sphere at the bottom. Typically used with <a href="../control/walking_character/">CharacterControls</a>: A cylinder-shaped body does not get stuck at corners and vertical obstacles; the rounded top and bottom do not get stuck on stair steps and ground obstacles.</p></td>
<td><p>Persons, animals.</p></td>
</tr>
<tr class="even">
<td><p>SimplexCollisionShape()</p></td>
<td><p>A physical point, line, triangle, or rectangle Shape, defined by one to four points.</p></td>
<td><p>Guardrails</p></td>
</tr>
<tr class="odd">
<td><p>PlaneCollisionShape()</p></td>
<td><p>A 2D plane. Very fast.</p></td>
<td><p>Flat solid floor or wall.</p></td>
</tr>
</tbody>
</table>

All non-mesh CollisionShapes can be used for dynamic, kinematic, as well as static Spatials. (Code samples see below)

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 40%" />
<col style="width: 35%" />
</colgroup>
<thead>
<tr class="header">
<th>Mesh CollisionShapes</th>
<th>Usage</th>
<th>Examples</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>MeshCollisionShape</p></td>
<td><p>A mesh-accurate shape for static or kinematic Spatials. Can have complex shapes with openings and appendages.<br />
<strong>Limitations:</strong> Collisions between two mesh-accurate shapes cannot be detected, only non-mesh shapes can collide with this shape. This Shape does not work with dynamic Spatials.</p></td>
<td><p>A whole static game level model.</p></td>
</tr>
<tr class="even">
<td><p>HullCollisionShape</p></td>
<td><p>A less accurate shape for dynamic Spatials that cannot easily be represented by a CompoundShape.<br />
<strong>Limitations:</strong> The shape is convex (behaves as if you gift-wrapped the object), i.e. openings, appendages, etc, are not individually represented.</p></td>
<td><p>A dynamic 3D model.</p></td>
</tr>
<tr class="odd">
<td><p>GImpactCollisionShape</p></td>
<td><p>A mesh-accurate shape for dynamic Spatials. It uses <a href="http://gimpact.sourceforge.net/">http://gimpact.sourceforge.net/</a>.<br />
<strong>Limitations:</strong> CPU intensive, use sparingly! We recommend using HullCollisionShape (or CompoundShape) instead to improve performance. Collisions between two mesh-accurate shapes cannot be detected, only non-mesh shapes can collide with this shape.</p></td>
<td><p>Complex dynamic objects (like spiders) in Virtual Reality or scientific simulations.</p></td>
</tr>
<tr class="even">
<td><p>HeightfieldCollisionShape</p></td>
<td><p>A mesh-accurate shape optimized for static terrains. This shape is much faster than other mesh-accurate shapes.<br />
<strong>Limitations:</strong> Requires heightmap data. Collisions between two mesh-accurate shapes cannot be detected, only non-mesh shapes can collide with this shape.</p></td>
<td><p>Static terrains.</p></td>
</tr>
</tbody>
</table>

On a CollisionShape, you can apply a few properties

<table>
<colgroup>
<col style="width: 30%" />
<col style="width: 45%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>CollisionShape Method</th>
<th>Property</th>
<th>Examples</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setScale(new Vector3f(2f,2f,2f))</p></td>
<td><p>You can change the scale of collisionshapes (whether it be, Simple or Mesh). You cannot change the scale of a CompoundCollisionShape however. A sphere collision shape, will change its radius based on the X component of the vector passed in. You must scale a collision shape before attaching it to the physicsSpace, or you must re-add it to the physicsSpace each time the scale changes.</p></td>
<td><p>Scale a player in the Y axis by 2:<br />
<code>new Vector3f(1f,2f,1f)</code></p></td>
</tr>
</tbody>
</table>

The mesh-accurate shapes can use a CollisionShapeFactory as constructor (code samples see below).

!!! important
    Pick the simplest and most applicable shape for the mesh for what you want to do: If you give a box a sphere collision shape, it will roll; if you give a ball a box collision shape, it will sit on a slope. If the shape is too big, the object will seem to float; if the shape is too small it will seem to sink into the ground. During development and debugging, you can make collision shapes visible by adding the following line after the bulletAppState initialization:

    ```java
    bulletAppState.setDebugEnabled(true);
    ```

### CollisionShape Code Samples

- One way of using a constructor and a Geometry’s mesh for static Spatials:

<!-- -->

    MeshCollisionShape level_shape =
        new MeshCollisionShape(level_geo.getMesh());

- One way of using a constructor and a Geometry’s mesh for dynamic Spatials:

<!-- -->

    HullCollisionShape shape =
        new HullCollisionShape(katamari_geo.getMesh());

- Creating a mesh-based compound shape for a static node and its children:

<!-- -->

    CollisionShape myComplexShape =
        CollisionShapeFactory.createMeshShape(myComplexGeometry);

- Creating a dynamic HullCollisionShape shape (or CompoundCollisionShape with HullCollisionShapes as children) for a Geometry:

<!-- -->

    CollisionShape shape =
        CollisionShapeFactory.createDynamicMeshShape(spaceCraft);

- An angular, non-mesh-accurate compound shape:

<!-- -->

    CollisionShape boxShape =
        CollisionShapeFactory.createBoxShape(crate_geo);

- A round, non-mesh-accurate compound shape:

<!-- -->

    SphereCollisionShape sphereShape =
        new SphereCollisionShape(1.0f);

## Create PhysicsControl

BulletPhysics are available in jME3 through PhysicsControls classes from the com.jme3.bullet.control package. jME3’s PhysicsControl classes directly extend BulletPhysics objects and are the recommended way to use physics in a jME3 application. PhysicsControls are flexible and can be added to any Spatial to make it act according to physical properties.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 40%" />
<col style="width: 40%" />
</colgroup>
<thead>
<tr class="header">
<th>Standard PhysicsControls</th>
<th>Usage</th>
<th>Examples</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>RigidBodyControl</p></td>
<td><p>The most commonly used PhysicsControl. You can use it for dynamic objects (solid objects that freely affected by collisions, forces, or gravity), for static objects (solid but not affected by any forces), or kinematic objects (remote-controlled solid objects).</p></td>
<td><p>Impacting projectiles, moving obstacles like crates, rolling and bouncing balls, elevators, flying aircraft or space ships.<br />
Solid immobile floors, walls, static obstacles.</p></td>
</tr>
<tr class="even">
<td><p>GhostControl</p></td>
<td><p>Use for collision and intersection detection between physical objects. A GhostControl itself is <em>non-solid</em> and invisible. GhostControl moves with the Spatial it is attached to. Use GhostControls to <a href="../collision/physics_listeners/">implement custom game interactions</a> by adding it to a visible Geometry.</p></td>
<td><p>A monster’s “aggro” radius, CharacterControl collisions, motion detectors, photo-electric alarm sensors, poisonous or radioactive perimeters, life-draining ghosts, etc.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 40%" />
<col style="width: 40%" />
</colgroup>
<thead>
<tr class="header">
<th>Special PhysicsControls</th>
<th>Usage</th>
<th>Examples</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>VehicleControl<br />
PhysicsVehicleWheel</p></td>
<td><p>Special Control used for <a href="../control/vehicles/">"terrestrial" vehicles with suspension and wheels</a>.</p></td>
<td><p>Cars, tanks, hover crafts, ships, motorcycles…</p></td>
</tr>
<tr class="even">
<td><p>CharacterControl</p></td>
<td><p>Special Control used for <a href="../control/walking_character/">Walking Character</a>s.</p></td>
<td><p>Upright walking persons, animals, robots…</p></td>
</tr>
<tr class="odd">
<td><p>BetterCharacterControl</p></td>
<td><p>Special Control used for <a href="../control/walking_character/">Walking Character</a>s.</p></td>
<td><p>Upright walking persons, animals, robots. Replaces CharacterControl.</p></td>
</tr>
<tr class="even">
<td><p>RagDollControl</p></td>
<td><p>Special Control used for <a href="../control/ragdoll/">collapsing, flailing, or falling characters</a></p></td>
<td><p>Falling persons, animals, robots, “Rag” dolls</p></td>
</tr>
</tbody>
</table>

Click the links for details on the special PhysicsControls. This article is about RigidBodyControl.

### Physics Control Code Samples

The most commonly used physics control is RigidBodyControl. The RigidBodyControl constructor takes up to two parameters: a collision shape and a mass (a float in kilograms). The mass parameter also determines whether the object is dynamic (movable) or static (fixed). For a static object such as a floor or wall, specify zero mass.

```java
RigidBodyControl myThing_phys =
    new RigidBodyControl( myThing_shape , 123.0f ); // dynamic
```

```java
RigidBodyControl myDungeon_phys =
    new RigidBodyControl( myDungeon_shape , 0.0f ); // static
```

!!! important
    If you give your floor a non-zero mass, it will fall out of the scene!

The following creates a box Geometry with the correct default BoxCollisionShape:

```java
Box b = new Box(1,1,1);
Geometry box_geo = new Geometry("Box", b);
box_geo.addControl(new RigidBodyControl( 1.0f )); // explicit non-zero mass, implicit BoxCollisionShape
```

The following creates a MeshCollisionShape for a whole loaded (static) scene:

```java
...
gameLevel.addControl(new RigidBodyControl(0.0f)); // explicit zero mass, implicit MeshCollisionShape
```

!!! tip
    Spheres and Boxes automatically fall back on the correct default CollisionShape if you do not specify a CollisionShape in the RigidBodyControl constructor. Complex static objects can fall back on MeshCollisionShapes, unless it is a Node, in which case it will become a CompoundCollisionShape containing a MeshCollisionShape.

## Add PhysicsControl to Spatial

For each physical Spatial in the scene:

1.  Add a PhysicsControl to a Spatial.

    ```java
    myThing_geo.addControl(myThing_phys);
    ```

2.  Remember to also attach the Spatial to the rootNode, as always!

## Add PhysicsControl to PhysicsSpace

The PhysicsSpace is an object in BulletAppState that is like a rootNode for Physics Controls.

- Just like you add the Geometry to the rootNode, you add its PhysicsControl to the PhysicsSpace.

<!-- -->

    bulletAppState.getPhysicsSpace().add(myThing_phys);
    rootNode.attachChild(myThing_geo);

- When you remove a Geometry from the scene and detach it from the rootNode, also remove the PhysicsControl from the PhysicsSpace:

<!-- -->

    bulletAppState.getPhysicsSpace().remove(myThing_phys);
    myThing_geo.removeFromParent();

!!! tip
    You can either add the *PhysicsControl* to the PhysicsSpace, or add the PhysicsControl to the Geometry and then add the *Geometry* to the PhysicsSpace. jME3 understands both and the outcome is the same.

## Changing the Scale of a PhysicsControl

To change the scale of a PhysicsControl you must change the scale of the collisionshape which belongs to it.

MeshCollisionShapes can have a scale correctly set, but it only works when being constructed on a geometry (not a node). CompoundCollisionShapes cannot be scaled at this time(the type obtained when creating a CollisionShape from a Node i.e using imported models).

When you import a model from blender, it often comes as a Node (even if it only contains 1 mesh), which is by de-facto automatically converted to a CompoundCollisionShape. So when you try to scale this it won’t work! Below illustrates an example, of how to scale an imported model:

```java
// Doesn't scale
// This modified version contains Node -> Geometry (name = "MonkeyHeadGeom")
Spatial model = assetManager.loadModel("Models/MonkeyHead.j3o");
model.addControl(new RigidBodyControl(0));
// Won't work as this is now a CompoundCollisionShape containing a MeshCollisionShape
model.getControl(RigidBodyControl.class).getCollisionShape().setScale(new Vector3f(2, 2, 2));
bulletAppState.getPhysicsSpace().add(model);

// Works fine
Spatial model = assetManager.loadModel("Models/MonkeyHead.j3o"); // Same Model
 // IMPORTANT : You must navigate to the Geometry for this to work
Geometry geom = ((Geometry) ((Node) model).getChild("MonkeyHeadGeom"));
geom.addControl(new RigidBodyControl(0));
// Works great (scaling of a MeshCollisionShape)
geom.getControl(RigidBodyControl.class).getCollisionShape().setScale(new Vector3f(2, 2, 2));
bulletAppState.getPhysicsSpace().add(geom);
```

With the corresponding output below:

<img src="http://i.imgur.com/Josua.png" style="width:45.0%" alt="http://i.imgur.com/fAXlF.png" /> <img src="http://i.imgur.com/fAXlF.png" style="width:45.0%" alt="http://i.imgur.com/fAXlF.png" />

### PhysicsSpace Code Samples

The PhysicsSpace also manages global physics settings. Typically, you can leave the defaults, and you don’t need to change the following settings, but it’s good to know what they are for:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>bulletAppState.getPhysicsSpace() Method</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setGravity(new Vector3f(0, -9.81f, 0));</p></td>
<td><p>Specifies the global gravity.</p></td>
</tr>
<tr class="even">
<td><p>setAccuracy(1f/60f);</p></td>
<td><p>Specifies physics accuracy. The higher the accuracy, the slower the game. Decrease value if objects are passing through one another, or bounce oddly. (e.g. Change value from 1f/60f to something like 1f/80f.)</p></td>
</tr>
<tr class="odd">
<td><p>setMaxSubSteps(4);</p></td>
<td><p>Compensates low FPS: Specifies the maximum amount of extra steps that will be used to step the physics when the game fps is below the physics fps. This limits how many fixed simulation steps can be performed during a slow frame; it does not by itself guarantee determinism. For example a maximum number of 2 can compensate for framerates as low as 30 fps (physics has a default accuracy of 60 fps). Note that setting this value too high can make the physics drive down its own fps in case its overloaded.</p></td>
</tr>
<tr class="even">
<td><p>setWorldMax(new Vector3f(10000f, 10000f, 10000f));<br />
setWorldMin(new Vector3f(-10000f, -10000f, -10000f));</p></td>
<td><p>Specifies the size of the physics space as two opposite corners (only applies to AXIS_SWEEP broadphase).</p></td>
</tr>
</tbody>
</table>

## Specify Physical Properties

After you have registered, attached, and added everything, you can adjust physical properties or apply forces.

On a RigidBodyControl, you can set the following physical properties.

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>RigidBodyControl Method</th>
<th>Property</th>
<th>Examples</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setGravity(new Vector3f(0f,-9.81f,0f))</p></td>
<td><p>You can change the gravity of individual physics objects after they were added to the PhysicsSpace. Gravity is a vector pointing from this Spatial towards the source of gravity. The longer the vector, the stronger is gravity.<br />
If gravity is the same absolute direction for all objects (e.g. on a planet surface), set this vector globally on the PhysicsSpace object and not individually.<br />
If the center of gravity is relative (e.g. towards a black hole) then setGravity() on each Spatial to constantly adjust the gravity vectors at each tick of their update() loops.</p></td>
<td><p>For planet earth:<br />
<code>new Vector3f(0f,-9.81f,0f)</code></p></td>
</tr>
<tr class="even">
<td><p>setMass(1f)</p></td>
<td><p>Sets the mass in kilogram. Dynamic objects have masses &gt; 0.0f. Heavy dynamic objects need more force to be moved and light ones move with small amounts of force.<br />
Static immobile objects (walls, floors, including buildings and terrains) must have a mass of zero!</p></td>
<td><p>Person: 60f, ball: 1.0f<br />
Floor: 0.0f (!)</p></td>
</tr>
<tr class="odd">
<td><p>setFriction(1f)</p></td>
<td><p>Friction.<br />
Slippery objects have low friction. The ground has high friction.</p></td>
<td><p>Ice, slides: 0.0f<br />
Soil, concrete, rock: 1.0f</p></td>
</tr>
<tr class="even">
<td><p>setRestitution(0.0f)</p></td>
<td><p>Bounciness. By default objects are not bouncy (0.0f). For a bouncy rubber object set this &gt; 0.0f.<br />
Both the object and the surface must have non-zero restitution for bouncing to occur.<br />
This setting has an impact on performance, so use it sparingly.</p></td>
<td><p>Brick: 0.0f<br />
Rubber ball: 1.0f</p></td>
</tr>
<tr class="odd">
<td><p>setCcdMotionThreshold()</p></td>
<td><p>The amount of motion in 1 physics tick to trigger the continuous motion detection in moving objects that push one another. Rarely used, but necessary if your moving objects get stuck or roll through one another.</p></td>
<td><p>around 0.5 to 1 * object diameter</p></td>
</tr>
</tbody>
</table>

On a RigidBodyControl, you can apply the following physical forces:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>RigidBodyControl Method</th>
<th>Motion</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setPhysicsLocation()</p></td>
<td><p>Positions the objects. Do not use setLocalTranslation() for physical objects. Important: Make certain not to make CollisionShapes overlap when positioning them.</p></td>
</tr>
<tr class="even">
<td><p>setPhysicsRotation()</p></td>
<td><p>Rotates the object. Do not use setLocalRotate() for physical objects.</p></td>
</tr>
<tr class="odd">
<td><p>setKinematic(true)</p></td>
<td><p>By default, RigidBodyControls are dynamic (kinematic=false) and are affected by forces. If you set kinematic=true, the object is no longer affected by forces, but it still affects others. A kinematic is solid, and must have a mass.<br />
(See detailed explanation below.)</p></td>
</tr>
</tbody>
</table>

### Kinematic vs Dynamic vs Static

Physical objects can overlap temporarily during contact resolution; avoid spawning solid objects deeply intersecting.

- can detect collisions and report several values about the impact.

- can respond to collisions dynamically, or statically, or kinematically.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>Property</th>
<th>Static</th>
<th>Kinematic</th>
<th>Dynamic</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Examples</p></td>
<td><p>Immobile obstacles: Floors, walls, buildings, …</p></td>
<td><p>Remote-controlled solid objects: Airships, meteorites, elevators, doors; networked or remote-controlled NPCs; invisible “airhooks” for hinges and joints.</p></td>
<td><p>Interactive objects: Rolling balls, movable crates, falling pillars, zero-g space ship…</p></td>
</tr>
<tr class="even">
<td><p>Does it have a mass?</p></td>
<td><p>no, 0.0f</p></td>
<td><p>yes<sup>[<a href="../physics/#_footnotedef_1" id="_footnoteref_1" title="View footnote.">1</a>]</sup>, &gt;0.0f</p>
<hr />
<span id="_footnotedef_1"></span> <a href="../physics/#_footnoteref_1">1</a>. Inertia is calculated for kinematic objects, and you need mass to do that.</td>
<td><p>yes, &gt;0.0f</p></td>
</tr>
<tr class="odd">
<td><p>How does it move?</p></td>
<td><p>never</p></td>
<td><p>setLocalTranslation();</p></td>
<td><p>setLinearVelocity(); applyForce();<br />
setWalkDirection(); for CharacterControl</p></td>
</tr>
<tr class="even">
<td><p>How to place in scene?</p></td>
<td><p>setPhysicsLocation();<br />
setPhysicsRotation();</p></td>
<td><p>setLocalTranslation();<br />
setLocalRotation();</p></td>
<td><p>setPhysicsLocation();<br />
setPhysicsRotation();</p></td>
</tr>
<tr class="odd">
<td><p>Can it move and push others?</p></td>
<td><p>no</p></td>
<td><p>yes</p></td>
<td><p>yes</p></td>
</tr>
<tr class="even">
<td><p>Is is affected by forces?<br />
(Falls when it mid-air? Can be pushed by others?)</p></td>
<td><p>no</p></td>
<td><p>no</p></td>
<td><p>yes</p></td>
</tr>
<tr class="odd">
<td><p>How to activate this behaviour?</p></td>
<td><p>setMass(0f);<br />
setKinematic(false);</p></td>
<td><p>setMass(1f);<br />
setKinematic(true);</p></td>
<td><p>setMass(1f);<br />
setKinematic(false);</p></td>
</tr>
</tbody>
</table>

#### When Do I Use Kinematic Objects?

- Kinematics are solid and characters can “stand” on them.

- When they collide, Kinematics push dynamic objects, but a dynamic object never pushes a Kinematic.

- You can hang kinematics up “in mid-air” and attach other PhysicsControls to them using [hinges and joints](joint/hinges_and_joints.md). Picture them as “air hooks” for flying aircraft carriers, floating islands in the clouds, suspension bridges, swings, chains…

- You can use Kinematics to create mobile remote-controlled physical objects, such as moving elevator platforms, flying blimps/airships. You have full control how Kinematics move, they never “fall” or “topple” over.

!!! important
    The position of a kinematic RigidBodyControl is updated automatically depending on its spatial’s translation. You move Spatials with a kinematic RigidBodyControl programmatically, that means you write translation and rotation code in the update loop. You describe the motion of kinematic objects either by using methods such as `setLocalTranslation()` or `move()`, or by using a <a href="../../core/cinematic/motionpath/" class="xref page">MotionPath</a>.

## Forces: Moving Dynamic Objects

Use the following methods to move dynamic physical objects.

| PhysicsControl Method                      | Motion                                                                                                                                              |
|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| setLinearVelocity(new Vector3f(0f,0f,1f))  | Set the linear speed of this object.                                                                                                                |
| setAngularVelocity(new Vector3f(0f,0f,1f)) | Set the rotational speed of the object; the x, y and z component are the speed of rotation around that axis.                                        |
| applyCentralForce(…)                       | Move (push) the object once with a certain moment, expressed as a Vector3f.                                                                         |
| applyForce(…)                              | Move (push) the object once with a certain moment, expressed as a Vector3f. Optionally, you can specify where on the object the pushing force hits. |
| applyTorque(…)                             | Rotate (twist) the object once around its axes, expressed as a Vector3f.                                                                            |
| applyImpulse(…)                            | An idealised change of momentum. This is the kind of push that you would use on a pool billiard ball.                                               |
| applyTorqueImpulse(…)                      | An idealised change of momentum. This is the kind of push that you would use on a pool billiard ball.                                               |
| clearForces()                              | Clears accumulated forces and torques; it does not reset existing linear or angular velocity.                                                                                    |

!!! important
    It is technically possible to position PhysicsControls using setLocalTranslation(), e.g. to place them in their start position in the scene. However you must be very careful not to cause an “impossible” state where one physical object overlaps with another! Within the game, you typically use the setters shown here exclusively.

PhysicsControls also support the following advanced features:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>PhysicsControl Method</th>
<th>Property</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setCollisionShape(collisionShape)</p></td>
<td><p>Changes the collision shape after creation.</p></td>
</tr>
<tr class="even">
<td><p>setCollideWithGroups()<br />
setCollisionGroup()<br />
addCollideWithGroup(COLLISION_GROUP_01)<br />
removeCollideWithGroup(COLLISION_GROUP_01)</p></td>
<td><p>Collision Groups are integer bit masks – enums are available in the CollisionObject. All physics objects are by default in COLLISION_GROUP_01. Configure each object’s group and collision mask according to the chosen backend; both objects’ filtering settings matter. Use this to improve performance by grouping objects that will never collide in different groups (the the engine saves times because it does not need to check on them).</p></td>
</tr>
<tr class="odd">
<td><p>setDamping(float, float)</p></td>
<td><p>The first value is the linear threshold and the second the angular. This simulates dampening of forces, for example for underwater scenes.</p></td>
</tr>
<tr class="even">
<td><p>setAngularFactor(1f)</p></td>
<td><p>Set the amount of rotation that will be applied. A value of zero will cancel all rotational force outcome. (?)</p></td>
</tr>
<tr class="odd">
<td><p>setSleepingThreshold(float,float)</p></td>
<td><p>Sets the sleeping thresholds which define when the object gets deactivated to save resources. The first value is the linear threshold and the second the angular. Low values keep the object active when it barely moves (slow precise performance), high values put the object to sleep immediately (imprecise fast performance). (?)</p></td>
</tr>
<tr class="even">
<td><p>setCcdMotionThreshold(0f)</p></td>
<td><p>Sets the amount of motion that has to happen in one physics tick to trigger the continuous motion detection in moving objects that push one another. This avoids the problem of fast objects moving through other objects. Set to zero to disable (default).</p></td>
</tr>
<tr class="odd">
<td><p>setCcdSweptSphereRadius(.5f)</p></td>
<td><p>Bullet does not use the full collision shape for continuous collision detection, instead it uses a “swept” sphere shape to approximate a motion, which can be imprecise and cause strange behaviors such as objects passing through one another or getting stuck. Only relevant for fast moving dynamic bodies.</p></td>
</tr>
</tbody>
</table>

!!! tip
    You can `setApplyPhysicsLocal(true)` for an object to make it move relatively to its local physics space. You would do that if you need a physics space that moves with a node (e.g. a spaceship with artificial gravity surrounded by zero-g space). By default, it’s set to false, and all movement is relative to the world.

## Best Practices

- **Multiple Objects Too Slow?** Do not overuse PhysicsControls. Although PhysicsControls are put to “sleep” when they are not moving, creating a world solely out of dynamic physics objects will quickly bring you to the limits of your computer’s capabilities.  
  **Solution:** Improve performance by replacing some physical Spatials with non-physical Spatials. Use the non-physical ones for non-solid things for which you do not need to detect collisions – foliage, plants, effects, ghosts, all remote or unreachable objects.

- **Complex Shape Too Slow?** Breaking the level into manageable pieces helps the engine improve performance: The less CPU-intensive [broadphase](http://en.wikipedia.org/wiki/Sweep_and_prune) filters out parts of the scene that are out of reach. It only calculates the collisions for objects that are actually close to the action.  
  **Solution:** A huge static city or terrain model should never be loaded as one huge mesh. Divide the scene into multiple physics objects, with each its own CollisionShape. Choose the most simple CollisionShape possible; use mesh-accurate shapes only for the few cases where precision is more important than speed. For example, you can use the very fast `PlaneCollisionShape` for flat streets, floors and the outside edge of the scene, if you keep these pieces separate.

- **Eject?** If you have physical nodes jittering wildly and being ejected for no apparent reason, it means you have created an impossible state – solid objects overlapping. This can happen when you position solid spatials too close to other solid spatials, e.g. when moving them with setLocalTranslation().  
  **Solution:** Use the debug mode to make CollisionShapes visible and verify that CollisionShapes do not overlap.

<!-- -->

    bulletAppState.setDebugEnabled(true);

- **Buggy?** If you get weird behaviour, such as physical nodes passing through one another, or getting stuck for no reason.  
  **Solution:** Look at the physics space accessors and change the accuracy and other parameters.

- **Need more interactivity?** You can actively *control* a physical game by triggering forces. You may also want to be able *respond* to collisions, e.g. by subtracting health, awarding points, or by playing a sound.  
  **Solution:** To specify how the game responds to collisions, you use [Physics Listeners](collision/physics_listeners.md).
