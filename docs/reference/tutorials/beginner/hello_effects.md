# jMonkeyEngine 3 Tutorial (12) - Hello Effects

<img src="../../../../reference-assets/tutorials/_images/beginner/beginner-effect-fire.png" width="150" height="165" alt="beginner-effect-fire.png" />

When you see one of the following in a game, then a particle system is likely behind it:

- Fire, flames, sparks;

- Rain, snow, waterfalls, leaves;

- Explosions, debris, shockwaves;

- Dust, fog, clouds, smoke;

- Insects swarms, meteor showers;

- Magic spells.

Particle systems are one way to represent these effects; meshes, shaders and other techniques may also be useful. In very simple terms:

- The difference between an explosion and a dust cloud is the speed of the particle effect.

- The difference between flames and a waterfall is the direction and the color of the particle effect.

Particle effects can be animated (e.g. sparks, drops) and static (strands of grass, hair). Non-particle effects include bloom/glow, and motion blur/afterimage. In this tutorial you learn how to make animated particles (com.jme3.effect).

!!! tip
    Some examples use assets from the separate `org.jmonkeyengine:jme3-testdata` module. Check the [engine version catalog](https://github.com/jMonkeyEngine/jmonkeyengine/blob/v3.10.0-beta3/gradle/libs.versions.toml) for a compatible test-data version, or supply equivalent assets and update their paths.

## Sample Code

```java
package jme3test.helloworld;

import com.jme3.app.SimpleApplication;
import com.jme3.effect.ParticleEmitter;
import com.jme3.effect.ParticleMesh;
import com.jme3.material.Material;
import com.jme3.math.ColorRGBA;
import com.jme3.math.Vector3f;

/** Sample 11 - how to create fire, water, and explosion effects. */
public class HelloEffects extends SimpleApplication {

  public static void main(String[] args) {
    HelloEffects app = new HelloEffects();
    app.start();
  }

  @Override
  public void simpleInitApp() {

    ParticleEmitter fire =
            new ParticleEmitter("Emitter", ParticleMesh.Type.Triangle, 30);
    Material mat_red = new Material(assetManager,
            "Common/MatDefs/Misc/Particle.j3md");
    mat_red.setTexture("Texture", assetManager.loadTexture(
            "Effects/Explosion/flame.png"));
    fire.setMaterial(mat_red);
    fire.setImagesX(2);
    fire.setImagesY(2); // 2x2 texture animation
    fire.setEndColor(  new ColorRGBA(1f, 0f, 0f, 1f));   // red
    fire.setStartColor(new ColorRGBA(1f, 1f, 0f, 0.5f)); // yellow
    fire.getParticleInfluencer().setInitialVelocity(new Vector3f(0, 2, 0));
    fire.setStartSize(1.5f);
    fire.setEndSize(0.1f);
    fire.setGravity(0, 0, 0);
    fire.setLowLife(1f);
    fire.setHighLife(3f);
    fire.getParticleInfluencer().setVelocityVariation(0.3f);
    rootNode.attachChild(fire);

    ParticleEmitter debris =
            new ParticleEmitter("Debris", ParticleMesh.Type.Triangle, 10);
    Material debris_mat = new Material(assetManager,
            "Common/MatDefs/Misc/Particle.j3md");
    debris_mat.setTexture("Texture", assetManager.loadTexture(
            "Effects/Explosion/Debris.png"));
    debris.setMaterial(debris_mat);
    debris.setImagesX(3);
    debris.setImagesY(3); // 3x3 texture animation
    debris.setRotateSpeed(4);
    debris.setSelectRandomImage(true);
    debris.getParticleInfluencer().setInitialVelocity(new Vector3f(0, 4, 0));
    debris.setStartColor(ColorRGBA.White);
    debris.setGravity(0, 6, 0);
    debris.getParticleInfluencer().setVelocityVariation(.60f);
    rootNode.attachChild(debris);
    debris.emitAllParticles();

//    ParticleEmitter water =
//            new ParticleEmitter("Emitter", ParticleMesh.Type.Triangle, 20);
//    Material mat_blue = new Material(assetManager,
//            "Common/MatDefs/Misc/Particle.j3md");
//    mat_blue.setTexture("Texture", assetManager.loadTexture(
//            "Effects/Explosion/flame.png"));
//    water.setMaterial(mat_blue);
//    water.setImagesX(2);
//    water.setImagesY(2); // 2x2 texture animation
//    water.setStartColor( ColorRGBA.Blue);
//    water.setEndColor( ColorRGBA.Cyan);
//    water.getParticleInfluencer().setInitialVelocity(new Vector3f(0, -4, 0));
//    water.setStartSize(1f);
//    water.setEndSize(1.5f);
//    water.setGravity(0,1,0);
//    water.setLowLife(1f);
//    water.setHighLife(1f);
//    water.getParticleInfluencer().setVelocityVariation(0.1f);
//    water.setLocalTranslation(0, 6, 0);
//    rootNode.attachChild(water);

  }
}
```

You should see an explosion that sends debris flying, and a fire. [More example code is here.](https://github.com/jMonkeyEngine/jmonkeyengine/tree/master/jme3-examples/src/main/java/jme3test/effect)

### Texture Animation and Variation

<img src="../../../../reference-assets/tutorials/_images/beginner/Debris.png" width="96" height="96" alt="Debris.png" />

Start by choosing a material texture for your effect. If you provide the emitter with a set of textures (see image), it can use them either for variation (random order), or as animation steps (fixed order).

Setting emitter textures works just as you have already learned in previous chapters. This time you base the material on the `Particle.j3md` material definition. Let’s have a closer look at the material for the Debris effect.

```java
    ParticleEmitter debris =
            new ParticleEmitter("Debris", ParticleMesh.Type.Triangle, 10);
    Material debris_mat = new Material(assetManager,
            "Common/MatDefs/Misc/Particle.j3md");
    debris_mat.setTexture("Texture", assetManager.loadTexture(
            "Effects/Explosion/Debris.png"));
    debris.setMaterial(debris_mat);
    debris.setImagesX(3);
    debris.setImagesY(3); // 3x3 texture animation
    debris.setSelectRandomImage(true);
        ...
```

1.  Create a material and load the texture.

2.  Tell the Emitter into how many animation steps (x\*y) the texture is divided.  
    The debris texture has 3x3 frames.

3.  Optionally, tell the Emitter whether the animation steps are to be at random, or in order.  
    For the debris, each particle chooses a random frame when it is emitted.

As you see in the debris example, texture animations improve effects because each “flame” or “piece” of debris now looks different. Also think of electric or magic effects, where you can create very interesting animations by using an ordered morphing series of lightning bolts; or flying leaves or snow flakes, for instance.

The fire material is created the same way, just using “Effects/Explosion/flame.png” texture, which has with 2x2 ordered animation steps.

### Default Particle Textures

The following particle textures are in the `jme3-testdata` module. Check the asset license before redistributing them.

| Texture Path                     | Dimension | Preview                                                                                                                       |
|----------------------------------|-----------|-------------------------------------------------------------------------------------------------------------------------------|
| Effects/Explosion/Debris.png     | 3\*3      | <img src="../../../../reference-assets/tutorials/_images/beginner/Debris.png" width="32" height="32" alt="Debris.png" />         |
| Effects/Explosion/flame.png      | 2\*2      | <img src="../../../../reference-assets/tutorials/_images/beginner/flame.png" width="32" height="32" alt="flame.png" />           |
| Effects/Explosion/flash.png      | 2\*2      | <img src="../../../../reference-assets/tutorials/_images/beginner/flash.png" width="32" height="32" alt="flash.png" />           |
| Effects/Explosion/roundspark.png | 1\*1      | <img src="../../../../reference-assets/tutorials/_images/beginner/roundspark.png" width="32" height="32" alt="roundspark.png" /> |
| Effects/Explosion/shockwave.png  | 1\*1      | <img src="../../../../reference-assets/tutorials/_images/beginner/shockwave.png" width="32" height="32" alt="shockwave.png" />   |
| Effects/Explosion/smoketrail.png | 1\*3      | <img src="../../../../reference-assets/tutorials/_images/beginner/smoketrail.png" width="32" height="32" alt="smoketrail.png" /> |
| Effects/Explosion/spark.png      | 1\*1      | <img src="../../../../reference-assets/tutorials/_images/beginner/spark.png" width="32" height="32" alt="spark.png" />           |
| Effects/Smoke/Smoke.png          | 1\*15     | <img src="../../../../reference-assets/tutorials/_images/beginner/Smoke.png" width="96" height="32" alt="Smoke.png" />           |

You can also place suitable particle textures under your project resources, for example `game-assets/src/main/assets/Effects`.

## Creating Custom Textures

For your game, you will likely create custom particle textures. Look at the fire example again.

```java
    ParticleEmitter fire =
            new ParticleEmitter("Emitter", ParticleMesh.Type.Triangle, 30);
    Material mat_red = new Material(assetManager,
            "Common/MatDefs/Misc/Particle.j3md");
    mat_red.setTexture("Texture", assetManager.loadTexture(
            "Effects/Explosion/flame.png"));
    fire.setMaterial(mat_red);
    fire.setImagesX(2);
    fire.setImagesY(2); // 2x2 texture animation
    fire.setEndColor(  new ColorRGBA(1f, 0f, 0f, 1f));   // red
    fire.setStartColor(new ColorRGBA(1f, 1f, 0f, 0.5f)); // yellow
```

<img src="../../../../reference-assets/tutorials/_images/beginner/flame.png" width="96" height="96" alt="flame.png" />

Compare the texture with the resulting effect.

- The texture alpha channel controls transparency. Its RGB values are multiplied by the particle color.

- Use transparent pixels for areas that should not be visible and suitable RGB values for the intended tint.

- You set the color using `setStartColor()` and `setEndColor()`.  
  For fire, it’s a gradient from yellow to red.

- With random image selection disabled, each particle advances through the sprite-sheet frames over its lifetime. Continuous emission creates new particles.

Create a grayscale texture in a graphic editor, and save it under your project resources, for example `game-assets/src/main/assets/Effects`. If you split up one image file into x\*y animation steps, make sure each square is of equal size–just as you see in the examples here.

### Emitter Parameters

A particle system is always centered around an emitter.

Use the `setShape()` method to change the EmitterShape:

- EmitterPointShape(Vector3f.ZERO) – particles emit from a point (default)

- EmitterSphereShape(Vector3f.ZERO,2f) – particles emit from a sphere-sized area

- EmitterBoxShape(new Vector3f(-1f,-1f,-1f),new Vector3f(1f,1f,1f)) – particles emit from a box-sized area

Example:

```java
emitter.setShape(new EmitterPointShape(Vector3f.ZERO));
```

You create different effects by changing the emitter parameters:

<table>
<colgroup>
<col style="width: 10%" />
<col style="width: 50%" />
<col style="width: 15%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>Parameter</th>
<th>Method</th>
<th>Default</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>number</p></td>
<td><p><code>setNumParticles()</code></p></td>
<td><p>N/A</p></td>
<td><p>The maximum number of particles visible at the same time. Value is specified by user in constructor. This influences the density and length of the “trail”.</p></td>
</tr>
<tr class="even">
<td><p>velocity</p></td>
<td><p><code>getParticleInfluencer().setInitialVelocity()</code></p></td>
<td><p>Vector3f.ZERO</p></td>
<td><p>Specify a vector how fast particles move and in which start direction.</p></td>
</tr>
<tr class="odd">
<td><p>direction</p></td>
<td><p><code>getParticleInfluencer().setVelocityVariation()</code><br />
<code>setFacingVelocity()</code><br />
<code>setRandomAngle()</code><br />
<code>setFaceNormal()</code><br />
<code>setRotateSpeed()</code></p></td>
<td><p>0.2f<br />
false<br />
false<br />
Vector3f.NAN<br />
0.0f</p></td>
<td><p>Optional accessors that control in which direction particles face while flying.</p></td>
</tr>
<tr class="even">
<td><p>lifetime</p></td>
<td><p><code>setLowLife()</code><br />
<code>setHighLife()</code></p></td>
<td><p>3f<br />
7f</p></td>
<td><p>Minimum and maximum time period before particles fade.</p></td>
</tr>
<tr class="odd">
<td><p>emission rate</p></td>
<td><p><code>setParticlesPerSec()</code></p></td>
<td><p>20</p></td>
<td><p>How many new particles are emitted per second.</p></td>
</tr>
<tr class="even">
<td><p>color</p></td>
<td><p><code>setStartColor()</code><br />
<code>setEndColor()</code></p></td>
<td><p>gray</p></td>
<td><p>Set to the same colors, or to two different colors for a gradient effect.</p></td>
</tr>
<tr class="odd">
<td><p>size</p></td>
<td><p><code>setStartSize()</code><br />
<code>setEndSize()</code></p></td>
<td><p>0.2f<br />
2f</p></td>
<td><p>Set to two different values for shrink/grow effect, or to same size for constant effect.</p></td>
</tr>
<tr class="even">
<td><p>gravity</p></td>
<td><p><code>setGravity()</code></p></td>
<td><p>0,0.1,0</p></td>
<td><p>Whether particles fall down (positive) or fly up (negative). Set to 0f for a zero-g effect where particles keep flying.</p></td>
</tr>
</tbody>
</table>

You can find details about [effect parameters](../../core/effect/particle_emitters.md#configure-parameters) here. Add and modify one parameter at a time, and try different values until you get the effect you want.

!!! tip
    Adjust the emitter properties in code and run the application to compare the results. Change one parameter at a time so you can see its effect.

## Exercise

Can you “invert” the fire effect into a small waterfall? Here some tips:

- Change the Red and Yellow color to Cyan and Blue

- Invert the velocity vector (direction) by using a negative number

- Swap start and end size

- Activate gravity by setting it to 0,1,0

## Conclusion

You have learned that many different effects can be created by changing the parameters and textures of one general emitter object.
