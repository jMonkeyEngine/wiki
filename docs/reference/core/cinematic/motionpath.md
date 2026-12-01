# MotionPath

A MotionPath describes the motion of a spatial between waypoints. The path can be linear or rounded. You use MotionPaths to remote-control a spatial, or the camera.

!!! tip
    If you want to remote-control a whole cutscene with several spatials moving at various times, then we recommend you use MotionPaths together with <a href="../cinematics/" class="xref page">Cinematics</a>.

## Sample Code

- [TestMotionPath.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/animation/TestMotionPath.java)

- [TestCameraMotionPath.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/animation/TestCameraMotionPath.java)

## What Are Way Points?

When shooting a movie scene, the director tells actors where to walk, for example, by drawing a series of small crosses on the floor. Cameramen often mount the camera on rails (so called dolly track) so they can follow along complex scenes more easily.

In JME3, you use MotionPaths to specify a series of positions for a character or the camera. A `MotionEvent` follows a MotionPath and updates its spatial as the event plays.

- **A way point** is one positions on a path.

- **A MotionPath** contains a list of all way points of one path.

The final shape of the path is computed using a linear interpolation or a [Catmull-Rom](http://www.mvps.org/directx/articles/catmull/) spline interpolation on the way points.

## Create a MotionPath

Create a Motionpath object and add way points to it.

```java
MotionPath path = new MotionPath();
path.addWayPoint(new Vector3f(10, 3, 0));
path.addWayPoint(new Vector3f(8, -2, 1));
...
```

You can configure the path as follows.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>MotionPath Method</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>path.setCycle(true)</p></td>
<td><p>Sets whether the motion along this path should be closed (true) or open-ended (false).</p></td>
</tr>
<tr class="even">
<td><p>path.addWayPoint(vector)</p></td>
<td><p>Adds individual waypoints to this path. The order is relevant.</p></td>
</tr>
<tr class="odd">
<td><p>path.removeWayPoint(vector)<br />
removeWayPoint(index)</p></td>
<td><p>Removes a way point from this path. You can specify the point that you want to remove as vector or as integer index.</p></td>
</tr>
<tr class="even">
<td><p>path.setCurveTension(0.83f)</p></td>
<td><p>Sets Catmull-Rom spline tension. To choose linear interpolation explicitly, use <code>setPathSplineType(Spline.SplineType.Linear)</code>.</p></td>
</tr>
<tr class="odd">
<td><p>path.getNbWayPoints()</p></td>
<td><p>Returns the number of waypoints in this path.</p></td>
</tr>
<tr class="even">
<td><p>path.enableDebugShape(assetManager,rootNode)</p></td>
<td><p>Shows a line that visualizes the path. Use this during development and for debugging so you see what you are doing.</p></td>
</tr>
<tr class="odd">
<td><p>path.disableDebugShape()</p></td>
<td><p>Hides the line that visualizes the path. Use this for the release build.</p></td>
</tr>
</tbody>
</table>

Create and play a `MotionEvent` for a spatial after defining the path:

```java
MotionEvent motion = new MotionEvent(spatial, path);
motion.play();
```

## MotionPathListener

You can hook interactions into a playing MotionPath. Register a MotionPathListener to the MotionPath to track whether way points have been reached, and then trigger a custom action. The onWayPointReach() method of the interface gives you access to the MotionEvent object `control`, and an integer value representing the current wayPointIndex.

In this example, you just print the status at every way point. In a game you could trigger actions here: Transformations, animations, sounds, game actions (attack, open door, etc).

```java
path.addListener( new MotionPathListener() {
  public void onWayPointReach(MotionEvent control, int wayPointIndex) {
    if (path.getNbWayPoints() == wayPointIndex + 1) {
      System.out.println(control.getSpatial().getName() + " has finished moving. ");
    } else {
      System.out.println(control.getSpatial().getName() + " has reached way point " + wayPointIndex);
    }
  }
});
```
