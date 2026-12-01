# Lights

Lights make geometry visible and give a scene shape. Add a `DirectionalLight` for sun-like illumination, a `PointLight` for a lamp, or a `SpotLight` for a focused beam. A [light probe](pbr.md) supplies environment lighting for PBR materials.

![Examples of light sources](assets/light-sources.png)

```java
DirectionalLight sun = new DirectionalLight();
sun.setDirection(new Vector3f(-1, -2, -1).normalizeLocal());
sun.setColor(ColorRGBA.White);
rootNode.addLight(sun);
```

Lights attached to a spatial normally affect that spatial and its descendants. A light constructed with `true`, such as `new PointLight(true)`, is global: it can affect other parts of the scene as well. Keep the range of a point or spot light appropriate to the scene and test its effect rather than adding unnecessary lights.

Single-pass lighting is the default in current jMonkeyEngine; light batching is managed by the engine. Shadows require additional setup. See the [light package Javadoc](https://javadoc.jmonkeyengine.org/com/jme3/light/package-summary.html) for the individual light types.
