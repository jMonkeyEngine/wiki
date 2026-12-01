# jMonkeyEngine 3 Tutorial (5) - Hello Input System

By default, `SimpleApplication` provides a flying camera controlled with the WASD keys, arrow keys and mouse. Your game can define its own controls as well: for example, a key might make a character jump or a mouse click might select an object.

In this tutorial, you will map keyboard and mouse inputs to named actions, then respond to those actions in your application.

## Sample Code

```java
package jme3test.helloworld;

import com.jme3.app.SimpleApplication;
import com.jme3.material.Material;
import com.jme3.math.Vector3f;
import com.jme3.scene.Geometry;
import com.jme3.scene.shape.Box;
import com.jme3.math.ColorRGBA;
import com.jme3.input.KeyInput;
import com.jme3.input.MouseInput;
import com.jme3.input.controls.ActionListener;
import com.jme3.input.controls.AnalogListener;
import com.jme3.input.controls.KeyTrigger;
import com.jme3.input.controls.MouseButtonTrigger;

/** Sample 5 - how to map keys and mouse buttons to actions */

public class HelloInput extends SimpleApplication {

    public static void main(String[] args) {
        HelloInput app = new HelloInput();
        app.start();
    }

    private Geometry player;
    private Boolean isRunning = true;

    @Override
    public void simpleInitApp() {
        Box b = new Box(1, 1, 1);
        player = new Geometry("Player", b);
        Material mat = new Material(assetManager, "Common/MatDefs/Misc/Unshaded.j3md");
        mat.setColor("Color", ColorRGBA.Blue);
        player.setMaterial(mat);
        rootNode.attachChild(player);
        initKeys(); // load my custom keybinding
    }

    /** Custom Keybinding: Map named actions to inputs. */
    private void initKeys() {
        /* You can map one or several inputs to one named mapping. */
        inputManager.addMapping("Pause",  new KeyTrigger(KeyInput.KEY_P));
        inputManager.addMapping("Left",   new KeyTrigger(KeyInput.KEY_J));
        inputManager.addMapping("Right",  new KeyTrigger(KeyInput.KEY_K));
        inputManager.addMapping("Rotate", new KeyTrigger(KeyInput.KEY_SPACE),
                                          new MouseButtonTrigger(MouseInput.BUTTON_LEFT));
        /* Add the named mappings to the action listeners. */
        inputManager.addListener(actionListener, "Pause");
        inputManager.addListener(analogListener, "Left", "Right", "Rotate");

    }

  /** Use this listener for KeyDown/KeyUp events */
    final private ActionListener actionListener = new ActionListener() {
        @Override
        public void onAction(String name, boolean keyPressed, float tpf) {
            if (name.equals("Pause") && !keyPressed) {
                isRunning = !isRunning;
            }
        }
    };

  /** Use this listener for continuous events */
    final private AnalogListener analogListener = new AnalogListener() {
        @Override
        public void onAnalog(String name, float value, float tpf) {
            if (isRunning) {
                if (name.equals("Rotate")) {
                    player.rotate(0, value, 0);
                }
                if (name.equals("Right")) {
                    player.move((new Vector3f(value, 0,0)) );
                }
                if (name.equals("Left")) {
                    player.move(new Vector3f(-value, 0,0));
                }
            } else {
                System.out.println("Press P to unpause.");
            }
        }
    };
}
```

Build and run the example.

- Press the Spacebar or click to rotate the cube.

- Press the <span class="kbd">J</span> and <span class="kbd">K</span> keys to move the cube.

- Press <span class="kbd">P</span> to pause and unpause the game. While paused, the game should not respond to any input, other than <span class="kbd">P</span>.

## Defining Mappings and Triggers

First you register each mapping name with its trigger(s). Remember the following:

- An input trigger can be a key press or mouse action.

  - For example a mouse movement, a mouse click, or pressing the letter <span class="kbd">P</span> .

- The mapping name is a string that you can choose.

  - The name should describe the action (e.g. “Rotate”), and not the trigger. Because the trigger can change.

- One named mapping can have several triggers.

  - For example, the “Rotate” action can be triggered by a click and by pressing the spacebar.

Have a look at the code:

1.  You register the mapping named “Rotate” to the Spacebar key trigger.  
    `new KeyTrigger(KeyInput.KEY_SPACE)`).

2.  In the same line, you also register “Rotate” to an alternative mouse click trigger.  
    `new MouseButtonTrigger(MouseInput.BUTTON_LEFT)`

3.  You map the `Pause`, `Left`, `Right` mappings to the P, J, K keys, respectively.

    ```java
        /* You can map one or several inputs to one named mapping. */
        inputManager.addMapping("Pause",  new KeyTrigger(KeyInput.KEY_P));
        inputManager.addMapping("Left",   new KeyTrigger(KeyInput.KEY_J));
        inputManager.addMapping("Right",  new KeyTrigger(KeyInput.KEY_K));
        inputManager.addMapping("Rotate", new KeyTrigger(KeyInput.KEY_SPACE),
                                          new MouseButtonTrigger(MouseInput.BUTTON_LEFT));
    ```

Now you need to register your trigger mappings.

1.  You register the pause action to the ActionListener, because it is an “on/off” action.

2.  You register the movement actions to the AnalogListener, because they are gradual actions.

    ```java
        /* Add the named mappings to the action listeners. */
        inputManager.addListener(actionListener,"Pause");
        inputManager.addListener(analogListener,"Left", "Right", "Rotate");
    ```

This code goes into the `simpleInitApp()` method. But since we will likely add many keybindings, we extract these lines and wrap them in an auxiliary method, `initKeys()`. The `initKeys()` method is not part of the Input Controls interface – you can name it whatever you like. Just don’t forget to call your method from the `simpleInitApp()` method.

## Implementing the Actions

You have mapped action names to input triggers. Now you specify the actions themselves.

The two important methods here are the `ActionListener` with its `onAction()` method, and the `AnalogListener` with its `onAnalog()` method. In these two methods, you test for each named mapping, and call the game action you want to trigger.

In this example, we trigger the following actions:

1.  The *Rotate* mapping triggers the action `player.rotate(0, value, 0)`.

2.  The *Left* and *Right* mappings increase and decrease the player’s x coordinate.

3.  The *Pause* mapping flips a boolean `isRunning`.

4.  We also want to check the boolean `isRunning` before any action (other than unpausing) is executed.

```java
  /** Use this listener for KeyDown/KeyUp events */
    final private ActionListener actionListener = new ActionListener() {
        @Override
        public void onAction(String name, boolean keyPressed, float tpf) {
            if (name.equals("Pause") && !keyPressed) {
                isRunning = !isRunning;
            }
        }
    };

  /** Use this listener for continuous events */
    final private AnalogListener analogListener = new AnalogListener() {
        @Override
        public void onAnalog(String name, float value, float tpf) {
            if (isRunning) {
                if (name.equals("Rotate")) {
                    player.rotate(0, value, 0);
                }
                if (name.equals("Right")) {
                    player.move((new Vector3f(value, 0,0)) );
                }
                if (name.equals("Left")) {
                    player.move(new Vector3f(-value, 0,0));
                }
            } else {
                System.out.println("Press P to unpause.");
            }
        }
    };
```

You can also combine both listeners into one, the engine will send the appropriate events to each method (onAction or onAnalog).

For example:

```java
private class MyCombinedListener implements AnalogListener, ActionListener {

    @Override
    public void onAction(String name, boolean keyPressed, float tpf) {
        if (name.equals("Pause") && !keyPressed) {
            isRunning = !isRunning;
        }
    }

    @Override
    public void onAnalog(String name, float value, float tpf) {
        if (isRunning) {
            if (name.equals("Rotate")) {
                player.rotate(0, value, 0);
            }
            if (name.equals("Right")) {
                player.move((new Vector3f(value, 0,0)) );
            }
            if (name.equals("Left")) {
                player.move(new Vector3f(-value, 0,0));
            }
        } else {
            System.out.println("Press P to unpause.");
        }
    }
}
// ...
inputManager.addListener(combinedListener, new String[]{"Pause", "Left", "Right", "Rotate"});
```

It’s okay to use only one of the two Listeners, and not implement the other one, if you are not using this type of interaction. In the following, we have a closer look how to decide which of the two listeners is best suited for which situation.

## Analog, Pressed, or Released?

Technically, every input can be either an “analog” or a “digital” action. Here is how you find out which listener is the right one for which type of input.

Mappings registered to the **AnalogListener** are triggered repeatedly and gradually.

- Parameters:

  1.  JME gives you access to the name of the triggered action.

  2.  JME gives you access to a gradual value showing the strength of that input. In the case of a keypress that will be the tpf value for which it was pressed since the last frame. For other inputs such as a joystick which give analogue control though then the value will also indicate the strength of the input premultiplied by tpf. For an example on this go to [jMonkeyEngine 3 Tutorial (5) - Hello Input System - Variation over time key is pressed](hello_input_system/timekeypressed.md).

In order to see the total time that a key has been pressed for then the incoming value can be accumulated. The analogue listener may also need to be combined with an action listener so that you are notified when the key is released.

- Example: Navigational events (e.g. Left, Right, Rotate, Run, Strafe), situations where you interact continuously.

Mappings registered to the **ActionListener** are digital either-or actions – “Pressed” or “Released”? “On” or “Off”?

- Parameters:

  1.  JME gives you access to the name of the triggered action.

  2.  JME gives you access to a boolean whether the key is pressed or not.

- Example: Pause button, shooting, selecting, jumping, one-time click interactions.

!!! tip
    It’s very common that you want an action to be only triggered once, in the moment when the key is *released*. For instance when opening a door, flipping a boolean state, or picking up an item. To achieve that, you use an `ActionListener` and test for `… && !keyPressed`. For an example, look at the Pause button code:

    ```java
          if (name.equals("Pause") && !keyPressed) {
            isRunning = !isRunning;
          }
    ```

## Table of Triggers

You can find the list of input constants in the files `src/core/com/jme3/input/KeyInput.java`, `JoyInput.java`, and `MouseInput.java`. Here is an overview of the most common triggers constants:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Trigger</th>
<th>Code</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Mouse button: Left Click</p></td>
<td><p>MouseButtonTrigger(MouseInput.BUTTON_LEFT)</p></td>
</tr>
<tr class="even">
<td><p>Mouse button: Right Click</p></td>
<td><p>MouseButtonTrigger(MouseInput.BUTTON_RIGHT)</p></td>
</tr>
<tr class="odd">
<td><p>Keyboard: Characters and Numbers</p></td>
<td><p>KeyTrigger(KeyInput.KEY_X)</p></td>
</tr>
<tr class="even">
<td><p>Keyboard: Spacebar</p></td>
<td><p>KeyTrigger(KeyInput.KEY_SPACE)</p></td>
</tr>
<tr class="odd">
<td><p>Keyboard: Return, Enter</p></td>
<td><p>KeyTrigger(KeyInput.KEY_RETURN),<br />
KeyTrigger(KeyInput.KEY_NUMPADENTER)</p></td>
</tr>
<tr class="even">
<td><p>Keyboard: Escape</p></td>
<td><p>KeyTrigger(KeyInput.KEY_ESCAPE)</p></td>
</tr>
<tr class="odd">
<td><p>Keyboard: Arrows</p></td>
<td><p>KeyTrigger(KeyInput.KEY_UP),<br />
KeyTrigger(KeyInput.KEY_DOWN)<br />
KeyTrigger(KeyInput.KEY_LEFT),<br />
KeyTrigger(KeyInput.KEY_RIGHT)</p></td>
</tr>
</tbody>
</table>

!!! tip
    If you don’t recall an input constant during development, you benefit from an IDE’s code completion functionality: Place the caret after e.g. `KeyInput.|` and trigger code completion to select possible input identifiers.

## Listening For Joystick Connections

Joystick connection and disconnection support depends on the input backend and platform. For example, the desktop SDL input backend and iOS backend can emit these events. Check the behavior on each platform you target; see [Input and gamepads](../../../input.md) for controller bindings and vibration.

If your game requires handling the addition and removal of new joystick devices you can subscribe to a joystick connection listener. This will give you the opportunity to enable joystick movement, pause the game if the joystick is disconnected, change keybindings to mouse/keyboard.

```java
inputManager.addJoystickConnectionListener(new JoystickConnectionListener() {
            @Override
            public void onConnected(Joystick joystick) {
                System.out.println("Joystick connected: " + joystick.getName());
            }

            @Override
            public void onDisconnected(Joystick joystick) {
                System.out.println("Joystick Disconnected: " + joystick.getName());
            }
        });
```

## Exercises

1.  Add mappings for moving the player (box) up and down with the H and L keys!

2.  Modify the mappings so that you can also trigger the up an down motion with the mouse scroll wheel!

    !!! tip
        Use `new MouseAxisTrigger(MouseInput.AXIS_WHEEL, true)`

3.  In which situation would it be better to use variables instead of literals for the MouseInput/KeyInput definitions?

    ```java
    int usersPauseKey = KeyInput.KEY_P;
    ...
    inputManager.addMapping("Pause",  new KeyTrigger(usersPauseKey));
    ```

4.  Switch off the flyCam and override the WASD keys.

    !!! tip
        Use <a href="../../concepts/faq/#how-do-i-switch-between-third-person-and-first-person-view" class="xref page">flyCam.setEnabled(false);</a>

!!! important
    <a href="../solutions/#hello-input" class="xref page">Some proposed solutions</a>  
    **Be sure to try to solve them for yourself first!**

## Conclusion

You are now able to add custom interactions to your game: You know that you first have to define the key mappings, and then the actions for each mapping. You have learned to respond to mouse events and to the keyboard. You understand the difference between “analog” (gradually repeated) and “digital” (on/off) inputs.
