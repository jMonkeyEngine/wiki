# Cameras and viewports

A camera defines the view into a scene; a viewport renders a scene through a camera. `SimpleApplication` provides `cam` and a default fly camera. The fly camera is useful for development, but games often need their own movement rules.

```java
cam.setLocation(new Vector3f(0, 3, 10));
cam.lookAt(Vector3f.ZERO, Vector3f.UNIT_Y);
flyCam.setMoveSpeed(10f);
```

For a third-person prototype, `ChaseCamera` can follow a target spatial. Disable the fly camera when another camera controller owns the view. Perspective settings and near/far clipping affect what is visible and depth precision. A viewport can also have processors such as post-processing filters or shadows; see [rendering](rendering.md).
