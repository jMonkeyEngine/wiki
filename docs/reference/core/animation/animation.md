# Legacy Animation API

<a id="animation-in-jme3"></a>

!!! warning "Legacy API"
    This page documents the older `AnimControl` and `AnimChannel` APIs for maintaining existing projects. For new projects, use the [current animation guide](../anim/animation.md) and [Hello Animation](../../tutorials/beginner/hello_animation.md).

In 3D games, you do not only load static 3D models, you also want to be able to trigger animations in the model from the Java code.

## Requirements

JME3 only loads and plays animated models, it does not create them.

What is required for an animated model? ([See also: Animation terminology](../../tutorials/concepts/terminology.md#animation)

1.  For each model, you have to segment the model into a skeleton (**bone rigging**).

2.  For each motion, you have to specify how the animation distorts parts of the model (**skinning**).

3.  For each animation, you have to specify a series of snapshots of how the bones are positioned (**keyframes**).

4.  One model can contain several animations. You give every animation a name when you save it in the mesh editor.

Unless you download free models, or buy them from a 3D artist, you must create your animated models in an **external mesh editor** (for example, Blender) yourself.

- [Supported External File Types](../../getting-started/features.md#supported-external-file-types)

- [Exporting Blender assets as glTF](../../../gltf.md)

What is required in your JME3-based Java class?

- One Animation Control per animated model.

- As many Animation Channels per Control as you need to play your animations. In simple cases one channel is enough, sometimes you need two or more Channels per model to play gestures and motions in parallel.

## Code Samples

- [TestSpatialAnim.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/model/anim/TestSpatialAnim.java)

- [TestCustomAnim.java](https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-examples/src/main/java/jme3test/model/anim/TestCustomAnim.java)

## Controlling Animations

### The Animation Control

Create one `com.jme3.animation.AnimControl` object in your JME3 application for each animated model that you want to control. You have to register each animated model to one of these Animation Controls. The control object gives you access to the available animation sequences in the model.

```java
  AnimControl playerControl; // you need one Control per model
  Node player = (Node) assetManager.loadModel("Models/Oto/OtoOldAnim.j3o"); // load a model
  playerControl = player.getControl(AnimControl.class); // get control over this model
  playerControl.addListener(this); // add listener
```

### Animation Channels

An Animation Control has several Animation Channels (`com.jme3.animation.AnimChannel`). Each channel can play one animation sequence at a time.

There often are situations where you want to run several animation sequences at the same time, e.g. “shooting” while walking or “boxing” while jumping. In this case, you create several channels, assign an animation to each, and play them in parallel.

```java
  AnimChannel channel_walk = playerControl.createChannel();
  AnimChannel channel_jump = playerControl.createChannel();
  ...
```

To reset a Control, call `control.clearChannels()`.

### Skeleton Control

The Skeleton control deforms a model according to a skeleton. Use it to attach other geometries to your model such as clothing, weapons, accessories or a particle emitter effect. You access the control the same way as you would the AnimControl.

Control resides in the main node of your model

```java
SkeletonControl skeletonControl;

skeletonControl = player.getControl(SkeletonControl.class);
```

Control resides somewhere other than main node

```java
player.depthFirstTraversal(new SceneGraphVisitorAdapter() {
    @Override
    public void visit(Node node) {
        if (node.getControl(SkeletonControl.class) != null) {
            skeletonControl = node.getControl(SkeletonControl.class);
        }
    }
});
```

## Animation Control Properties

The following information is available for an AnimControl.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>AnimControl Property</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>createChannel()</p></td>
<td><p>Returns a new channel, controlling all bones by default.</p></td>
</tr>
<tr class="even">
<td><p>getNumChannels()</p></td>
<td><p>The number of channels registered to this Control.</p></td>
</tr>
<tr class="odd">
<td><p>getChannel(0)</p></td>
<td><p>Gets individual channels by index number. At most <code>getNumChannels()</code>.</p></td>
</tr>
<tr class="even">
<td><p>clearChannels()</p></td>
<td><p>Clear all channels in this control.</p></td>
</tr>
<tr class="odd">
<td><p>addListener(animEventListener)<br />
removeListener(animEventListener)<br />
clearListeners()</p></td>
<td><p>Adds or removes listeners to receive animation related events.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>AnimControl Property</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setAnimations(aniHashMap)</p></td>
<td><p>Sets the animations that this AnimControl is capable of playing. The animations must be compatible with the skeleton given in the constructor.</p></td>
</tr>
<tr class="even">
<td><p>addAnim(boneAnim)<br />
removeAnim(boneAnim)</p></td>
<td><p>Adds or removes an animation from this Control.</p></td>
</tr>
<tr class="odd">
<td><p>getAnimationNames()</p></td>
<td><p>A String Collection of names of all animations that this Control can play for this model.</p></td>
</tr>
<tr class="even">
<td><p>getAnim(“anim”)</p></td>
<td><p>Retrieve an animation from the list of animations.</p></td>
</tr>
<tr class="odd">
<td><p>getAnimationLength(“anim”)</p></td>
<td><p>Returns the length of the given named animation in seconds</p></td>
</tr>
</tbody>
</table>

| AnimControl Property | Usage                                           |
|----------------------|-------------------------------------------------|
| getSkeleton()        | The Skeleton object controlled by this Control. |

## Skeleton Control Properties

The following information is available for an SkeletonControl.

| SkeletonControl Property   | Usage                                                                                                                  |
|----------------------------|------------------------------------------------------------------------------------------------------------------------|
| getSkeleton()              | The Skeleton object controlled by this Control.                                                                        |
| getTargets()               | The Skin objects controlled by this Control, as Mesh array.                                                            |
| getAttachmentsNode(“bone”) | Returns the attachment node of a bone. Attach models and effects to this node to make them follow this bone’s motions. |

## Animation Channel Properties

The following properties are set per AnimChannel.

| AnimChannel Property            | Usage                                                                                                       |
|---------------------------------|-------------------------------------------------------------------------------------------------------------|
| setLoopMode(LoopMode.Loop);     | From now on, the animation on this channel will repeat from the beginning when it ends.                     |
| setLoopMode(LoopMode.DontLoop); | From now on, the animation on this channel will play once, and the freeze at the last keyframe.             |
| setLoopMode(LoopMode.Cycle);    | From now on, the animation on this channel will play forward, then backward, then again forward, and so on. |
| setSpeed(1f);                   | From now on, play this animation slower (\<1f) or faster (\>1f), or with default speed (1f).                |
| setTime(1.3f);                  | Fast-forward or rewind to a certain moment in time of this animation.                                       |

The following information is available for a channel.

| AnimChannel Property | Usage                                                                                                                                                   |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| getAnimationName()   | The name of the animation playing on this channel. Returns `null` when no animation is playing.                                                         |
| getLoopMode()        | The current loop mode on this channel. The returned com.jme3.animation enum can be LoopMode.Loop, LoopMode.DontLoop, or LoopMode.Cycle.                 |
| getAnimMaxTime()     | The total length of the animation on this channel. Or `0f` if nothing is playing.                                                                       |
| getTime()            | How long the animation on this channel has been playing. It returns `0f` if the channel has not started playing yet, or a value up to getAnimMaxTime(). |
| getControl()         | The AnimControl that belongs to this AnimChannel.                                                                                                       |

Use the following methods to add or remove individual bones to an AnimChannel. This is useful when you play two animations in parallel on two channels, and each controls a subset of the bones (e.g. one the arms, and the other the legs).

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>AnimChannel Methods</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>addAllBones()</p></td>
<td><p>Add all the bones of the model’s skeleton to be influenced by this animation channel. (default)</p></td>
</tr>
<tr class="even">
<td><p>addBone(“bone1”)<br />
addBone(bone1)</p></td>
<td><p>Add a single bone to be influenced by this animation channel.</p></td>
</tr>
<tr class="odd">
<td><p>addToRootBone(“bone1”)<br />
addToRootBone(bone1)</p></td>
<td><p>Add a series of bones to be influenced by this animation channel: Add all bones, starting from the given bone, to the root bone.</p></td>
</tr>
<tr class="even">
<td><p>addFromRootBone(“bone1”)<br />
addFromRootBone(bone1)</p></td>
<td><p>Add a series of bones to be influenced by this animation channel: Add all bones, starting from the given root bone, going towards the children bones.</p></td>
</tr>
</tbody>
</table>

## Playing Animations

Animations are played by channel.

!!! note
    Whether the animation channel plays continuously or only once, depends on the Loop properties you have set.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Channel Method</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>channel_walk.setAnim(“Walk”,0.50f);</p></td>
<td><p>Start the animation named “Walk” on channel channel_walk.<br />
The float value specifies the time how long the animation should overlap with the previous one on this channel. If set to 0f, then no blending will occur and the new animation will be applied instantly.</p></td>
</tr>
</tbody>
</table>

!!! tip
    Use the AnimEventLister below to react at the end or start of an animation cycle.

### Usage Example

In this short example, we define the space key to trigger playing the “Walk” animation on channel2.

```java
  public void simpleInitApp() {
    ...
    inputManager.addMapping("Walk", new KeyTrigger(KeyInput.KEY_SPACE));
    inputManager.addListener(actionListener, "Walk");
    ...
  }

  private ActionListener actionListener = new ActionListener() {
    public void onAction(String name, boolean keyPressed, float tpf) {
      if (name.equals("Walk") && !keyPressed) {
        if (!channel2.getAnimationName().equals("Walk")) {
          channel2.setLoopMode(LoopMode.Loop);
          channel2.setAnim("Walk", 0.50f);
        }
      }
    }
  };
```

## Animation Event Listener

A jME3 application that contains animations can implement the `com.jme3.animation.AnimEventListener` interface.

```java
public class HelloAnimation extends SimpleApplication
                     implements AnimEventListener { ... }
```

This optional Listener enables you to respond to animation start and end events, `onAnimChange()` and `onAnimCycleDone()`.

### Responding to Animation End

The `onAnimCycleDone()` event is invoked when an animation cycle has ended. For non-looping animations, this event is invoked when the animation is finished playing. For looping animations, this event is invoked each time the animation loop is restarted.

You have access to the following objects:

- The Control to which the listener is assigned.

- The animation channel being played.

- The name of the animation that has just finished playing.

```java
  public void onAnimCycleDone(AnimControl control, AnimChannel channel, String animName) {
    // test for a condition you are interested in, e.g. ...
    if (animName.equals("Walk")) {
      // respond to the event here, e.g. ...
      channel.setAnim("Stand", 0.50f);
    }
  }
```

### Responding to Animation Start

The `onAnimChange()` event is invoked every time before an animation is set by the user to be played on a given channel (`channel.setAnim()`).

You have access to the following objects:

- The Control to which the listener is assigned.

- The animation channel being played.

- The name of the animation that will start playing.

```java
  public void onAnimChange(AnimControl control, AnimChannel channel, String animName) {
    // test for a condition you are interested in, e.g. ...
    if (animName.equals("Walk")) {
      // respond to the event here, e.g. ...
      channel.setAnim("Reset", 0.50f);
    }
  }
```
