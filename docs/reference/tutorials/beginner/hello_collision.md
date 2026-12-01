# jMonkeyEngine 3 Tutorial (9) - Hello Collision

In this tutorial, you will build a simple room with solid walls and a floor, then move through it using a first-person character. The static scene uses a `RigidBodyControl`, while the character uses a `CharacterControl` and the camera follows its physics-driven movement. The same ideas can serve as a starting point for a maze or a first-person game.

<img src="../../../../reference-assets/tutorials/_images/beginner/beginner-scene.png" width="360" height="281" alt="beginner-scene.png" />

## Sample Code

Add the `jme3-jbullet` physics module to your generated project. The sample builds a floor and walls in code, so no external model download is required. The historical illustration above shows the original town scene; the current sample uses a simple room. You can replace the room with a glTF scene after you have verified its scale and collision geometry.

```java
package jme3test.helloworld;

import com.jme3.app.SimpleApplication;
import com.jme3.bullet.BulletAppState;
import com.jme3.bullet.collision.shapes.CapsuleCollisionShape;
import com.jme3.bullet.collision.shapes.CollisionShape;
import com.jme3.bullet.control.CharacterControl;
import com.jme3.bullet.control.RigidBodyControl;
import com.jme3.bullet.util.CollisionShapeFactory;
import com.jme3.input.KeyInput;
import com.jme3.input.controls.ActionListener;
import com.jme3.input.controls.KeyTrigger;
import com.jme3.light.AmbientLight;
import com.jme3.light.DirectionalLight;
import com.jme3.math.ColorRGBA;
import com.jme3.math.Vector3f;
import com.jme3.material.Material;
import com.jme3.scene.Geometry;
import com.jme3.scene.Node;
import com.jme3.scene.shape.Box;
import com.jme3.scene.Spatial;

/**
 * Example 9 - How to make walls and floors solid.
 * This collision code uses Physics and a custom Action Listener.
 * @author normen, with edits by Zathras
 */
public class HelloCollision extends SimpleApplication
        implements ActionListener {

  private CharacterControl player;
  final private Vector3f walkDirection = new Vector3f();
  private boolean left = false, right = false, up = false, down = false;

  //Temporary vectors used on each frame.
  //They here to avoid instantiating new vectors on each frame
  final private Vector3f camDir = new Vector3f();
  final private Vector3f camLeft = new Vector3f();

  public static void main(String[] args) {
    HelloCollision app = new HelloCollision();
    app.start();
  }

  @Override
  public void simpleInitApp() {
    /** Set up Physics */
    BulletAppState bulletAppState = new BulletAppState();
    stateManager.attach(bulletAppState);

    // We re-use the flyby camera for rotation, while positioning is handled by physics
    viewPort.setBackgroundColor(new ColorRGBA(0.7f, 0.8f, 1f, 1f));
    flyCam.setMoveSpeed(0);
    setUpKeys();
    setUpLight();

    // Build a room. A loaded glTF scene can be used here instead.
    Spatial sceneModel = createRoom();

    // We set up collision detection for the scene by creating a
    // compound collision shape and a static RigidBodyControl with mass zero.
    CollisionShape sceneShape =
            CollisionShapeFactory.createMeshShape(sceneModel);
    RigidBodyControl landscape = new RigidBodyControl(sceneShape, 0);
    sceneModel.addControl(landscape);

    // We set up collision detection for the player by creating
    // a capsule collision shape and a CharacterControl.
    // The CharacterControl offers extra settings for
    // size, step height, jumping, falling, and gravity.
    // We also put the player in its starting position.

    CapsuleCollisionShape capsuleShape = new CapsuleCollisionShape(1.5f, 6f, 1);
    player = new CharacterControl(capsuleShape, 0.05f);
    player.setJumpSpeed(20);
    player.setFallSpeed(30);
    player.setGravity(30);
    player.setPhysicsLocation(new Vector3f(0, 10, 0));

    // We attach the scene and the player to the rootnode and the physics space,
    // to make them appear in the game world.
    rootNode.attachChild(sceneModel);
    bulletAppState.getPhysicsSpace().add(landscape);
    bulletAppState.getPhysicsSpace().add(player);

  }

  private Spatial createRoom() {
    Node room = new Node("room");
    Material material = new Material(assetManager, "Common/MatDefs/Misc/Unshaded.j3md");
    material.setColor("Color", ColorRGBA.LightGray);
    Geometry floor = new Geometry("floor", new Box(20, 0.5f, 20));
    floor.setLocalTranslation(0, -0.5f, 0);
    floor.setMaterial(material);
    room.attachChild(floor);
    Geometry wall = new Geometry("wall", new Box(20, 5, 0.5f));
    wall.setLocalTranslation(0, 5, -15);
    wall.setMaterial(material);
    room.attachChild(wall);
    return room;
  }

  private void setUpLight() {
    // We add light so we see the scene
    AmbientLight al = new AmbientLight();
    al.setColor(ColorRGBA.White.mult(1.3f));
    rootNode.addLight(al);

    DirectionalLight dl = new DirectionalLight();
    dl.setColor(ColorRGBA.White);
    dl.setDirection(new Vector3f(2.8f, -2.8f, -2.8f).normalizeLocal());
    rootNode.addLight(dl);
  }

  /** We over-write some navigational key mappings here, so we can
   * add physics-controlled walking and jumping: */
  private void setUpKeys() {
    inputManager.addMapping("Left", new KeyTrigger(KeyInput.KEY_A));
    inputManager.addMapping("Right", new KeyTrigger(KeyInput.KEY_D));
    inputManager.addMapping("Up", new KeyTrigger(KeyInput.KEY_W));
    inputManager.addMapping("Down", new KeyTrigger(KeyInput.KEY_S));
    inputManager.addMapping("Jump", new KeyTrigger(KeyInput.KEY_SPACE));
    inputManager.addListener(this, "Left");
    inputManager.addListener(this, "Right");
    inputManager.addListener(this, "Up");
    inputManager.addListener(this, "Down");
    inputManager.addListener(this, "Jump");
  }

  /** These are our custom actions triggered by key presses.
   * We do not walk yet, we just keep track of the direction the user pressed. */
   @Override
  public void onAction(String binding, boolean value, float tpf) {
    if (binding.equals("Left")) {
      if (value) { left = true; } else { left = false; }
    } else if (binding.equals("Right")) {
      if (value) { right = true; } else { right = false; }
    } else if (binding.equals("Up")) {
      if (value) { up = true; } else { up = false; }
    } else if (binding.equals("Down")) {
      if (value) { down = true; } else { down = false; }
    } else if (binding.equals("Jump") && value) {
      player.jump();
    }
  }

  /**
   * This is the main event loop--walking happens here.
   * We check in which direction the player is walking by interpreting
   * the camera direction forward (camDir) and to the side (camLeft).
   * The setWalkDirection() command is what lets a physics-controlled player walk.
   * We also make sure here that the camera moves with player.
   */
  @Override
    public void simpleUpdate(float tpf) {
        camDir.set(cam.getDirection()).multLocal(0.6f);
        camLeft.set(cam.getLeft()).multLocal(0.4f);
        walkDirection.set(0, 0, 0);
        if (left) {
            walkDirection.addLocal(camLeft);
        }
        if (right) {
            walkDirection.addLocal(camLeft.negate());
        }
        if (up) {
            walkDirection.addLocal(camDir);
        }
        if (down) {
            walkDirection.addLocal(camDir.negate());
        }
        player.setWalkDirection(walkDirection);
        cam.setLocation(player.getPhysicsLocation());
    }
}
```

Run the sample. You should see a floor and a wall. Use WASD and the mouse to move and look around, and press Space to jump. The character should collide with the wall and land on the floor. The example has no boundary on the other sides of the room.

## Understanding the Code

Let’s start with the class declaration:

```java
public class HelloCollision extends SimpleApplication
        implements ActionListener { ... }
```

This example extends `SimpleApplication`, a convenient application base class. You make this class implement the `ActionListener` interface because you want to customize the navigational inputs later.

```java
  private CharacterControl player;
  final private Vector3f walkDirection = new Vector3f();
  private boolean left = false, right = false, up = false, down = false;

  //Temporary vectors used on each frame.
  //They here to avoid instantiating new vectors on each frame
  final private Vector3f camDir = new Vector3f();
  final private Vector3f camLeft = new Vector3f();
```

You initialize a few private fields:

- The (invisible) first-person player is represented by a CharacterControl object.

- The fields `walkDirection` and the four Booleans are used for physics-controlled navigation.

- camDir and camLeft are temporary vectors used later when computing the walkingDirection from the cam position and rotation

Let’s have a look at all the details:

## Initializing the Game

As usual, you initialize the game in the `simpleInitApp()` method.

```java
    viewPort.setBackgroundColor(new ColorRGBA(0.7f,0.8f,1f,1f));
    flyCam.setMoveSpeed(0);
    setUpKeys();
    setUpLight();
```

1.  You set the background color to light blue, since this is a scene with a sky.

2.  You use the default `flyCam` to rotate the camera. Its movement speed is set to zero because the physics character controls the camera position.

3.  The auxiliary method `setUpLight()` adds your light sources.

4.  The auxiliary method `setUpKeys()` configures input mappings–we will look at it later.

### The Physics-Controlled Scene

This sample uses `jme3-jbullet`, the engine’s Java Bullet integration. Other [physics modules](../../../physics.md), including Minie, may have different APIs and platform requirements; consult the selected module’s documentation.

Create a `BulletAppState` and attach it to the application state manager. It provides the physics space used by this example.

```java
    BulletAppState bulletAppState = new BulletAppState();
    stateManager.attach(bulletAppState);
```

The `createRoom()` helper builds a floor and wall. A scene loaded from glTF can also provide the spatial, as long as its geometry is suitable for collision-shape generation:

```java
Spatial sceneModel = createRoom();
```

```java
    CollisionShape sceneShape =
      CollisionShapeFactory.createMeshShape((Node) sceneModel);
    RigidBodyControl landscape = new RigidBodyControl(sceneShape, 0);
    sceneModel.addControl(landscape);
    rootNode.attachChild(sceneModel);
```

To make the room solid and use collision detection, you add a RigidBodyControl to the `sceneModel` Spatial. The RigidBodyControl for a complex model takes two arguments: a collision shape and the object’s mass.

- JME3 offers a `CollisionShapeFactory` that precalculates a mesh-accurate collision shape for a Spatial. You choose to generate a `CompoundCollisionShape` (which has MeshCollisionShapes as its children) because this type of collision shape is optimal for immobile objects, such as terrain, houses, and whole shooter levels.

- You set the mass to zero since a scene is static and its mass is irrelevant.

- Add the control to the Spatial to give it physical properties.

- As always, attach the sceneModel to the rootNode to make it visible.

!!! tip
    Remember to add a light source so you can see the scene.

### The Physics-Controlled Player

A first-person player is typically invisible. When you use the default flyCam as first-person cam, it does not even test for collisions and runs through walls. This is because the flyCam control does not have any physical shape assigned. In this code sample, you represent the first-person player as an (invisible) physical shape. You use the WASD keys to steer this physical shape around, while the physics engine manages for you how it walks along solid walls and on solid floors and jumps over solid obstacles. Then you simply make the camera follow the walking shape’s location – and you get the illusion of being a physical body in a solid environment seeing through the camera.

So let’s set up collision detection for the first-person player.

```java
    CapsuleCollisionShape capsuleShape = new CapsuleCollisionShape(1.5f, 6f, 1);
```

Again, you create a CollisionShape: This time you choose a CapsuleCollisionShape, a cylinder with a rounded top and bottom. This shape is optimal for a person: It’s tall and the roundness helps to get stuck less often on obstacles.

- Supply the CapsuleCollisionShape constructor with the desired radius and height of the bounding capsule to fit the shape of your character. In this example the radius is 1.5 units and the cylinder height is 6 units; the rounded ends add to the overall height.

- The final integer argument specifies the orientation of the cylinder: 1 is the Y-axis, which fits an upright person. For animals which are longer than high you would use 0 or 2 (depending on how it is rotated).

```java
    player = new CharacterControl(capsuleShape, 0.05f);
```

!!! tip
    “Does that CollisionShape make me look fat?” If you ever get confusing physics behaviour, remember to have a look at the collision shapes. Add the following line after the bulletAppState initialization to make the shapes visible:

    ```java
    bulletAppState.setDebugEnabled(true);
    ```

Now you use the CollisionShape to create a `CharacterControl` that represents the first-person player. The last argument of the CharacterControl constructor (here `.05f`) is the size of a step that the character should be able to surmount.

```java
    player.setJumpSpeed(20);
    player.setFallSpeed(30);
    player.setGravity(30);
```

Apart from step height and character size, the `CharacterControl` lets you configure jumping, falling, and gravity speeds. Adjust the values to fit your game situation. There are some important nuances when setting these variable that are explained in greater detail in the [onAction()](hello_collision.md) topic later.

```java
    player.setPhysicsLocation(new Vector3f(0, 10, 0));
```

Finally we put the player in its starting position and update its state – remember to use `setPhysicsLocation()` instead of `setLocalTranslation()` now, since you are dealing with a physical object.

!!! important
    Choose an initial physics location above the floor and away from walls so the character does not start overlapping static geometry. Configure gravity and the jump and fall speeds for your chosen scene scale.

    ```java
    player.setGravity(30);
    player.setPhysicsLocation(new Vector3f(0, 10, 0));
    ```

### PhysicsSpace

Remember, in physical games, you must register all solid objects (usually the characters and the scene) to the PhysicsSpace!

```java
    bulletAppState.getPhysicsSpace().add(landscape);
    bulletAppState.getPhysicsSpace().add(player);
```

The invisible body of the character just sits there on the physical floor. It cannot walk yet – you will deal with that next.

## Navigation

`cam` is the application’s camera; its behavior depends on the controller you use. JME3 also offers a first-person controller, `flyCam`, which we use here to handle camera rotation. The `flyCam` control moves the camera using `setLocation()`.

However, you must redefine how walking (camera movement) is handled for physics-controlled objects: When you navigate a non-physical node (e.g. the default flyCam), you simply specify the *target location*. There are no tests that prevent the flyCam from getting stuck in a wall! When you move a PhysicsControl, you want to specify a *walk direction* instead. Then the PhysicsSpace can calculate for you how far the character can actually move in the desired direction – or whether an obstacle prevents it from going any further.

In short, you must re-define the flyCam’s navigational key mappings to use `setWalkDirection()` instead of `setLocalTranslation()`. Here are the steps:

### 1. inputManager

In the `simpleInitApp()` method, you re-configure the familiar WASD inputs for walking, and Space for jumping.

```java
private void setUpKeys() {
    inputManager.addMapping("Left", new KeyTrigger(KeyInput.KEY_A));
    inputManager.addMapping("Right", new KeyTrigger(KeyInput.KEY_D));
    inputManager.addMapping("Up", new KeyTrigger(KeyInput.KEY_W));
    inputManager.addMapping("Down", new KeyTrigger(KeyInput.KEY_S));
    inputManager.addMapping("Jump", new KeyTrigger(KeyInput.KEY_SPACE));
    inputManager.addListener(this, "Left");
    inputManager.addListener(this, "Right");
    inputManager.addListener(this, "Up");
    inputManager.addListener(this, "Down");
    inputManager.addListener(this, "Jump");
}
```

You can move this block of code into an auxiliary method `setupKeys()` and call this method from `simpleInitApp()`– to keep the code more readable.

### 2. onAction()

Remember that this class implements the `ActionListener` interface, so you can customize the flyCam inputs. The `ActionListener` interface requires you to implement the `onAction()` method: You register separate actions for physics-controlled movement; the fly camera remains responsible for looking around.

```java
@Override
  public void onAction(String binding, boolean value, float tpf) {
    if (binding.equals("Left")) {
      if (value) { left = true; } else { left = false; }
    } else if (binding.equals("Right")) {
      if (value) { right = true; } else { right = false; }
    } else if (binding.equals("Up")) {
      if (value) { up = true; } else { up = false; }
    } else if (binding.equals("Down")) {
      if (value) { down = true; } else { down = false; }
    } else if (binding.equals("Jump") && value) {
      player.jump();
    }
  }
```

The sample calls `player.jump()` when the jump key is pressed. `setJumpSpeed(20)` configures the jump speed for this `CharacterControl`; `setFallSpeed(30)` sets its fall-speed limit. These APIs are provided by the selected physics module, so check that module’s documentation when changing implementations.

For all other directions: Every time the user presses one of the WASD keys, you *keep track* of the direction the user wants to go, by storing this info in four directional Booleans. No actual walking happens here yet. The update loop is what acts out the directional info stored in the booleans, and makes the player move, as shown in the next topic, “setWalkDirection()”.

### 3. setWalkDirection()

Previously in the `onAction()` method, you have collected the info in which direction the user wants to go in terms of “forward” or “left”. In the update loop, you repeatedly poll the current rotation of the camera. You calculate the actual vectors to which “forward” or “left” corresponds in the coordinate system.

This last and most important code snippet goes into the `simpleUpdate()` method.

```java
 public void simpleUpdate(float tpf) {
        camDir.set(cam.getDirection()).multLocal(0.6f);
        camLeft.set(cam.getLeft()).multLocal(0.4f);
        walkDirection.set(0, 0, 0);
        if (left) {
            walkDirection.addLocal(camLeft);
        }
        if (right) {
            walkDirection.addLocal(camLeft.negate());
        }
        if (up) {
            walkDirection.addLocal(camDir);
        }
        if (down) {
            walkDirection.addLocal(camDir.negate());
        }
        player.setWalkDirection(walkDirection);
        cam.setLocation(player.getPhysicsLocation());
    }
```

This is how the walking is triggered:

1.  Initialize the vector `walkDirection` to zero. This is where you want to store the calculated walk direction.

    1.  Add to `walkDirection` the recent motion vectors that you polled from the camera. This way it is possible for a character to move forward and to the left simultaneously, for example!

    2.  This one last line does the “walking” magic:

        ```java
        player.setWalkDirection(walkDirection);
        ```

        Always use `setWalkDirection()` to make a physics-controlled object move continuously, and the physics engine handles collision detection for you.

    3.  Make the first-person camera object follow along with the physics-controlled player:

        ```java
        cam.setLocation(player.getPhysicsLocation());
        ```

!!! important
    Again, do not use `setLocalTranslation()` to walk the player around. You will get it stuck by overlapping with another physical object. You can put the player in a start position with `setPhysicsLocation()` if you make sure to place it a bit above the floor and away from obstacles.

## Conclusion

You have learned how to load a “solid” physical scene model and walk around in it with a first-person perspective. You learned to speed up the physics calculations by using the CollisionShapeFactory to create efficient CollisionShapes for complex Geometries. You know how to add PhysicsControls to your collidable geometries and you register them to the PhysicsSpace. You also learned to use `player.setWalkDirection(walkDirection)` to move collision-aware characters around, and not `setLocalTranslation()`.

**See also:**

- How to load models and scenes: [Hello Asset](hello_asset.md) and [exporting and importing glTF models](../../../gltf.md).

- [Terrain Collision](../../core/collision/terrain_collision.md)

- To learn more about complex physics scenes, where several mobile physical objects bump into each other, read [Hello Physics](hello_physics.md).

- FYI, there are simpler collision detection solutions without physics, too. Have a look at [jme3test.collision.TestTriangleCollision.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/collision/TestTriangleCollision.java).
