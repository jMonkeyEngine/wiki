# Math and transforms

jMonkeyEngine uses 3D vectors, quaternions and matrices in `com.jme3.math`. World coordinates are right-handed, with Y conventionally used as up. Local transforms are relative to a spatial's parent; world transforms include its ancestors.

```java
Vector3f position = new Vector3f(1, 2, 3);
Vector3f direction = new Vector3f(1, 0, 0).normalizeLocal();
Quaternion rotation = new Quaternion().fromAngleAxis(FastMath.HALF_PI, Vector3f.UNIT_Y);
spatial.setLocalTranslation(position);
spatial.setLocalRotation(rotation);
```

Angles in these APIs are normally in radians; `FastMath.DEG_TO_RAD` converts degrees. Many math methods have both a form that returns a new value and a `Local` form that changes the receiver, such as `add` and `addLocal`. This matters when a vector is shared. Compose rotations carefully: multiplication order changes the result.

See [Vector3f](https://javadoc.jmonkeyengine.org/com/jme3/math/Vector3f.html), [Quaternion](https://javadoc.jmonkeyengine.org/com/jme3/math/Quaternion.html), and the earlier [quaternion guide](https://wiki.jmonkeyengine.org/docs/3.9/core/math/quaternion.html).
