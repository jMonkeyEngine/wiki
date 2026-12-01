# Quaternion

## Quaternion

See [Javadoc](https://javadoc.jmonkeyengine.org/3.9/com/jme3/math/Quaternion.html)

### Definition

Quaternions define a subset of a hypercomplex number system. Quaternions are defined by (i<sup>2</sup> = j<sup>2</sup> = k<sup>2</sup> = ijk = -1). jME makes use of Quaternions because they allow for compact representations of rotations, or correspondingly, orientations, in 3D space. With only four float values, we can represent an object’s orientation, where a rotation matrix would require nine. They also require fewer arithmetic operations for concatenation.

Additional benefits of the Quaternion is reducing the chance of [Gimbal Lock](http://en.wikipedia.org/wiki/Gimbal_lock) and allowing for easily interpolation between two rotations (spherical linear interpolation or slerp).

While Quaternions are quite difficult to fully understand, there are an exceeding number of convenience methods to allow you to use them without having to understand the math behind it. Basically, these methods involve nothing more than setting the Quaternion’s x,y,z,w values using other means of representing rotations. The Quaternion is then contained in [Spatial](../scene/spatial.md) as its local rotation component.

Quaternion **q** has the form

**q** = \<\_w,x,y,z\_\> = *w + xi + yj + zk*

or alternatively, it can be written as:

**q** = **s** + **v**, where **s** represents the scalar part corresponding to the w-component of **q**, and **v** represents the vector part of the (x, y, z) components of **q**.

Multiplication of Quaternions uses the distributive law and adheres to the following rules with multiplying the imaginary components (i, j, k):

`i`<sup>`2`</sup>` = j`<sup>`2`</sup>` = k`<sup>`2`</sup>` = -1`+ `ij = -ji = k`+ `jk = -kj = i`+ `ki = -ik = j`

However, Quaternion multiplication is *not* commutative, so we have to pay attention to order.

**q<sub>1</sub>q<sub>2</sub>** = s<sub>1</sub>s<sub>2</sub> - **v<sub>1</sub>** dot **v<sub>2</sub>** + s<sub>1</sub>**v<sub>2</sub>** + s<sub>2</sub>**v<sub>1</sub>** + **v<sub>1</sub>** X **v<sub>2</sub>**

Quaternions also have conjugates where the conjugate of **q** is (s - **v**)

These basic operations allow us to convert various rotation representations to Quaternions.

### Angle Axis

You might wish to represent your rotations as Angle Axis pairs. That is, you define a axis of rotation and the angle with which to rotate about this axis. Quaternion defines a method `fromAngleAxis` (and `fromAngleNormalAxis`) to create a Quaternion from this pair. This is actually used quite a bit in jME demos to continually rotate objects. You can also obtain a Angle Axis rotation from an existing Quaternion using `toAngleAxis`.

#### Example - Rotate a Spatial Using fromAngleAxis

```java
//rotate about the Y-Axis by approximately 1 pi
Vector3f axis = Vector3f.UNIT_Y; // this equals (0, 1, 0) and does not require to create a new object
float angle = 3.14f;
s.setLocalRotation(new Quaternion().fromAngleAxis(angle, axis));
```

!!! tip
    Set a spatial’s rotation with `setLocalRotation(...)` so its transform is marked for update. Avoid mutating the quaternion returned by `getLocalRotation()` in place.

### Three Angles

You can also represent a rotation by defining three angles. The angles represent the rotation about the individual axes. Passing in a three-element array of floats defines the angles where the first element is X, second Y and third is Z. The method provided by Quaternion is `fromAngles` and can also fill an array using `toAngles`

#### Example - Rotate a Spatial Using fromAngles

```java
//rotate 1 radian on the x, 3 on the y and 0 on z
float[] angles = {1, 3, 0};
s.setLocalRotation(new Quaternion().fromAngles(angles));
```

### Three Axes

If you have three axes that define your rotation, where the axes define the left axis, up axis and directional axis respectively) you can make use of `fromAxes` to generate the Quaternion. The three axes must be normalized, mutually orthogonal and right-handed; the method does not validate the basis. Again, `toAxes` will populate a [Vector3f](../../tutorials/concepts/terminology.md#vectors) array.

#### Example - Rotate a Spatial Using fromAxes

```java
// A right-handed orthonormal basis rotated 45 degrees about X.
float c = FastMath.sqrt(0.5f);
Vector3f[] axes = {
    new Vector3f(1, 0, 0),
    new Vector3f(0, c, c),
    new Vector3f(0, -c, c)
};
s.setLocalRotation(new Quaternion().fromAxes(axes));
```

### Rotation Matrix

Commonly you might find yourself with a [Matrix](matrix.md) defining a [rotation](../../tutorials/concepts/rotate.md). In fact, it’s very common to contain a rotation in a Matrix, create a Quaternion, rotate the Quaternion, and then get the Matrix back. Quaternion contains a `fromRotationMatrix` method that will create the appropriate Quaternion based on the given Matrix. The `toRotationMatrix` will populate a given Matrix.

#### Example - Rotate a Spatial Using a Rotation Matrix

```java
Matrix3f mat = new Matrix3f();
mat.setColumn(0, new Vector3f(1,0,0));
mat.setColumn(1, new Vector3f(0,-1,0));
mat.setColumn(2, new Vector3f(0,0,-1));

s.setLocalRotation(new Quaternion().fromRotationMatrix(mat));
```

As you can see there are many ways to build a Quaternion. This allows you to work with rotations in a way that is conceptually easier to picture, but still build Quaternions for internal representation.

### Slerp

One of the biggest advantages to using Quaternions is allowing interpolation between two rotations. That is, if you have an initial Quaternion representing the original orientation of an object, and you have a final Quaternion representing the orientation you want the object to face, you can do this very smoothly with slerp. Simply supply the time, where time is \[0, 1\] and 0 is the initial rotation and 1 is the final rotation.

#### Example - Use Slerp to Rotate Between two Quaternions

```java
Quaternion q1 = new Quaternion();
Quaternion q2 = new Quaternion().fromAngleAxis(FastMath.PI, Vector3f.UNIT_Y);

// Store the halfway orientation separately and protect q2 from mutation.
Quaternion q3 = new Quaternion().slerp(q1, q2.clone(), 0.5f);
```

The three-argument `slerp` stores the result in the receiving quaternion and may negate its second argument; clone that argument if it must remain unchanged. The two-argument overload modifies the receiver and returns `void`.

------------------------------------------------------------------------

- See [3D-Rotations](../../tutorials/concepts/rotate.md) for troubleshooting and extra information on using quaternions.
