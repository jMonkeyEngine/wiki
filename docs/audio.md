# Audio

Use an `AudioNode` for a sound or music. Positional audio is useful for a sound source in the world; non-positional audio is suitable for music or interface feedback.

```java
AudioNode sound = new AudioNode(assetManager, "Sounds/click.ogg", AudioData.DataType.Buffer);
sound.setPositional(false);
rootNode.attachChild(sound);
sound.playInstance();
```

Short, frequently played effects can be buffered; streaming can be more appropriate for long tracks. The listener's position and orientation affect positional sounds. Keep volume controls accessible to players and test the audio backend on each target platform. See [AudioNode](https://javadoc.jmonkeyengine.org/com/jme3/audio/AudioNode.html).
