# Simple Water

jMonkeyEngine offers a SimpleWaterProcessor that turns any quad (flat rectangle) into a reflective water surface with waves. You can use this quad for simple limited water surfaces such as water troughs, shallow fountains, puddles, shallow water in channels. The `jme3-effects` module also provides the more feature-rich [WaterFilter](post-processor_water.md). Their costs and visual features differ; compare them on the target device.

Here is some background info for JME3’s basic water implementation:

- <https://www.bonzaisoftware.com/tnp/gl-water-tutorial/>

## SimpleWaterProcessor

A JME3 scene with water can use a `com.jme3.water.SimpleWaterProcessor` (which implements the SceneProcessor interface).

To achieve a water effect, JME3 uses shaders and a special material, `Common/MatDefs/Water/SimpleWater.j3md`. The water surface is a quad, and we use normal map and dU/dV map texturing to simulate the waves.

1.  Every frame, we render to three texture maps:

    - For the water surface (reflection), we take a snapshot of the environment, flip it upside down, and clip it to the visible water surface. Note that we do not actually use a “water” texture color map: The “texture” of the water is solely a distorted reflection.

    - For the “wavy” distortion (refraction), we use the derivative of a normal map, a dU/dV map.

    - For the fogginess of water (depth) we use a depth map from the terrains z-buffer.

2.  In the shaders, we add all of the texture maps together.

    - For the “bumpy” displacement of the waves, we use a normal map and a du/dv map that are shifted against each other over time to create the wave effect.

    - For the light reflection vectors on the water surface, we use the Fresnel formula, together with normal vectors.

    - We add specular lighting.

3.  (For the underwater caustics effect, we use splatted textures. – WIP/TODO)

## Usage

<img src="../../../../reference-assets/core/_images/effect/simplewater.png" width="384" height="288" alt="simplewater.png" />

1.  Create a `mainScene` Node

    1.  Attach the `mainScene` Node to the `rootNode`

2.  Load your `scene` Spatial

    1.  Add a light source to the `scene` Spatial

    2.  Attach the `scene` Spatial to the `mainScene` Node

3.  Load your [sky](../util/sky.md) Geometry

    1.  Attach the sky Geometry to the `mainScene` Node

4.  Create the SimpleWaterProcessor `waterProcessor`

    1.  Set the processor’s ReflectionScene to the `mainScene` Spatial (!)

    2.  Set the processor’s Plane to where you want your water surface to be

    3.  Set the processor’s WaterDepth, DistortionScale, and WaveSpeed

    4.  Attach the processor to the `viewPort`

5.  Create a Quad `quad`

    1.  Set the quad’s TextureCoordinates to specify the size of the waves

6.  Create a `water` Geometry from the Quad

    1.  Set the water’s translation and rotation (same Y value as Plane above!)

    2.  Set the water’s material to the processor’s output material

    3.  Attach the `water` Geometry to the `rootNode`. (Not to the mainScene!)

## Sample Code

The sample code can be found in [`TestSimpleWater.java`](https://github.com/jMonkeyEngine/jmonkeyengine/blob/445f7ed010199d30c484fe75bacef4b87f2eb38e/jme3-examples/src/main/java/jme3test/water/TestSimpleWater.java) and [`TestSceneWater.java`](https://github.com/jMonkeyEngine/jmonkeyengine/blob/445f7ed010199d30c484fe75bacef4b87f2eb38e/jme3-examples/src/main/java/jme3test/water/TestSceneWater.java).

Here is the most important part of the code:

```java
// we create a water processor
SimpleWaterProcessor waterProcessor = new SimpleWaterProcessor(assetManager);
waterProcessor.setReflectionScene(mainScene);

// we set the water plane
Vector3f waterLocation=new Vector3f(0,-6,0);
waterProcessor.setPlane(new Plane(Vector3f.UNIT_Y, waterLocation.dot(Vector3f.UNIT_Y)));
viewPort.addProcessor(waterProcessor);

// we set wave properties
waterProcessor.setWaterDepth(40);         // controls refraction depth response
waterProcessor.setDistortionScale(0.05f); // strength of waves
waterProcessor.setWaveSpeed(0.05f);       // speed of waves

// we define the wave size by setting the size of the texture coordinates
Quad quad = new Quad(400,400);
quad.scaleTextureCoordinates(new Vector2f(6f,6f));

// we create the water geometry from the quad
Geometry water=new Geometry("water", quad);
water.setLocalRotation(new Quaternion().fromAngleAxis(-FastMath.HALF_PI, Vector3f.UNIT_X));
water.setLocalTranslation(-200, -6, 250);
water.setShadowMode(ShadowMode.Receive);
water.setMaterial(waterProcessor.getMaterial());
rootNode.attachChild(water);
```

## Settings

You can lower the render size to gain higher performance:

```java
waterProcessor.setRenderSize(128,128);
```

The water-depth parameter affects how quickly the refraction texture becomes visible. Adjust it together with the processor’s transparency and color for the desired result.

```java
waterProcessor.setWaterDepth(40);
```

A higher distortion scale makes bigger waves.

```java
waterProcessor.setDistortionScale(0.05f);
```

A lower wave speed makes calmer water.

```java
waterProcessor.setWaveSpeed(0.05f);
```

Set the light position used by the simple-water material as appropriate for your scene:

```java
waterProcessor.setLightPosition(new Vector3f(0.55f, 10f, 0.15f));
```

Instead of creating a quad and specifying a plane, you can get a default waterplane from the processor:

```java
Geometry waterPlane = waterProcessor.createWaterGeometry(10, 10);
waterPlane.setLocalTranslation(-5, 0, 5);
waterPlane.setMaterial(waterProcessor.getMaterial());
```

You can offer a switch to set the water Material to a static texture – for users with slow PCs.
