# Animation

Export a rigged and animated glTF model from your authoring tool, then load it with the asset manager. Inspect the imported scene and use its animation controls to find available clips and play the ones your game needs. jMonkeyEngine's animation system uses `AnimComposer` and `SkinningControl` for modern skeletal animation.

```java
Spatial character = assetManager.loadModel("Models/Character/character.glb");
rootNode.attachChild(character);
AnimComposer composer = character.getControl(AnimComposer.class);
if (composer != null) {
    composer.setCurrentAction("Walk");
}
```

The animation control may be on a child rather than the root of an imported scene; traverse the hierarchy if needed. Clip names must match the exported asset. Keep gameplay state, physics and animation transitions coordinated by your own game code. See the [AnimComposer API](https://javadoc.jmonkeyengine.org/com/jme3/anim/AnimComposer.html).
