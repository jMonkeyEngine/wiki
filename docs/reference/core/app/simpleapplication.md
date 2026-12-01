# SimpleApplication

`com.jme3.app.SimpleApplication` is a convenient application base class. Your first game’s main class can extend it directly. When you feel confident you understand the features, you will typically extend SimpleApplication to create a custom base class for the type of games that you want to develop.

SimpleApplication gives you access to standard game features, such as a scene graph (rootNode), an asset manager, a user interface (guiNode), input manager, audio system, and a fly-by camera. Physics requires a separate module and application state. You call app.start() and app.stop() on your game instance to start or quit the application.

!!! important
    Use one application instance to own the game lifecycle. Other classes can receive references to services they need; <a href="../state/application_states/" class="xref page">application states</a> are one way to organize initialization, updates and cleanup.

!!! note
    See <a href="../../../tutorials/beginner/hello_simpleapplication/#the-future-of-simpleapplication" class="xref page">Organizing a Larger Application</a> for an introduction to using application states.

The following code sample shows the typical base structure of a jME3 game:

```java
import com.jme3.app.SimpleApplication;
import com.jme3.renderer.RenderManager;

public class MyBaseGame extends SimpleApplication {

    public static void main(String[] args){
        MyBaseGame app = new MyBaseGame();
        app.start();
    }

    @Override
    public void simpleInitApp() {
       /* Initialize the game scene here */
    }

    @Override
    public void simpleUpdate(float tpf) {
       /* Interact with game events in the main loop */
    }

    @Override
    public void simpleRender(RenderManager rm) {
       /* (optional) Make advanced modifications to frameBuffer and scene graph. */
    }
}
```

Let’s have a look at the API of the base class.

## Application Class

`SimpleApplication` extends `LegacyApplication`, an implementation of the `Application` interface. `Application` represents a generic real-time jMonkeyEngine application (i.e., not necessarily a game). Typically, you do not extend com.jme3.app.Application directly to create a game.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 75%" />
</colgroup>
<thead>
<tr class="header">
<th>Application class fields</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>viewPort<br />
getViewPort()</p></td>
<td><p>The view object for the default camera. You can register advanced <a href="../../effect/effects_overview/">post-processor filters</a> here.</p></td>
</tr>
<tr class="even">
<td><p>settings<br />
setSettings()</p></td>
<td><p>Use this AppSettings object to specify the display width and height (by default 640x480), color bit depth, z-buffer bits, anti-aliasing samples, and update frequency, video and audio renderer, asset manager.<br />
See: <a href="../../system/appsettings/">AppSettings</a>.</p></td>
</tr>
<tr class="odd">
<td><p>cam<br />
getCamera()</p></td>
<td><p>The default <a href="../../renderer/camera/">camera</a> provides perspective projection, 45° field of view, near plane = 1 wu, far plane = 1000 wu.</p></td>
</tr>
<tr class="even">
<td><p>assetManager<br />
getAssetManager()</p></td>
<td><p>An object that manages paths for loading models, textures, materials, sounds, etc.<br />
The <a href="../../asset/asset_manager/">Asset Manager</a> resolves asset keys relative to registered locator roots.</p></td>
</tr>
<tr class="odd">
<td><p>audioRenderer<br />
getAudioRenderer()</p></td>
<td><p>This object gives you access to the jME3 <a href="../../audio/audio/">audio</a> system.</p></td>
</tr>
<tr class="even">
<td><p>listener<br />
getListener()</p></td>
<td><p>This object represents the user’s ear for the jME3 <a href="../../audio/audio/">audio</a> system.</p></td>
</tr>
<tr class="odd">
<td><p>inputManager<br />
getInputManager()</p></td>
<td><p>Use the <a href="../../input/input_handling/">inputManager</a> to configure your custom inputs (mouse movement, clicks, key presses, etc) and set mouse pointer visibility.</p></td>
</tr>
<tr class="even">
<td><p>stateManager<br />
getStateManager()</p></td>
<td><p>You use the Application’s state manager to activate <a href="../state/application_states/">AppStates</a>, such as <a href="../../../physics/physics/">Physics</a>.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 75%" />
</colgroup>
<thead>
<tr class="header">
<th>Application methods</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setPauseOnLostFocus(true)</p></td>
<td><p>Set this boolean whether the game loop should stop running when ever the window loses focus (typical for single-player game). Set this to false for real-time and multi-player games that keep running.</p></td>
</tr>
<tr class="even">
<td><p>start()</p></td>
<td><p>Call this method to start a jME3 game. By default this opens a new jME3 window, initializes the scene, and starts the event loop.</p></td>
</tr>
<tr class="odd">
<td><p>restart()</p></td>
<td><p>Loads modified <a href="../../system/appsettings/">AppSettings</a> into the current application context.</p></td>
</tr>
<tr class="even">
<td><p>stop()</p></td>
<td><p>Stops the running jME3 game and closes the jME3 window.</p></td>
</tr>
<tr class="odd">
<td><p>start(Type.Headless) etc</p></td>
<td><p>Switch Context com.​jme3.​system.​JmeContext.Type when starting the application:<br />
Type.Display – jME application runs in a window of its own. (This is the default.)<br />
Type.Canvas – jME application is embedded in a <a href="../../../tutorials/how-to/java/swing_canvas/">Swing Canvas</a>.<br />
Type.Headless – jME application runs its event loop without calculating any view and without opening any window. Can be used for a <a href="../../../networking/headless_server/">Headless Server</a> application.<br />
Type.OffscreenSurface – jME application view is not shown and no window opens, but everything calculated and cached as bitmap (back buffer) for use by other applications.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 75%" />
</colgroup>
<thead>
<tr class="header">
<th>Internal class field/method</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>context<br />
getContext()</p></td>
<td><p>The application context contains the renderer, <a href="../../system/appsettings/">AppSettings</a>, timer, etc. Typically, you do not directly access the context object.</p></td>
</tr>
<tr class="even">
<td><p>inputEnabled</p></td>
<td><p>this internal boolean is true if you want the system to listen for user inputs, and false if you just want to play a non-interactive scene. You change the boolean using <a href="../../system/appsettings/">AppSettings</a>.</p></td>
</tr>
<tr class="odd">
<td><p>keyInput, mouseInput<br />
joyInput, touchInput</p></td>
<td><p>Default input contexts for keyboard, mouse, and joystick. Internally used to enable handling of joysticks or touch devices. The base classes contain key and mouse button enums.</p></td>
</tr>
<tr class="even">
<td><p>renderManager<br />
getRenderManager()<br />
renderer<br />
getRenderer();</p></td>
<td><p>Low-level and high-level rendering interface. Mostly used internally.</p></td>
</tr>
<tr class="odd">
<td><p>guiViewPort<br />
getGuiViewPort()</p></td>
<td><p>The view object for the orthogonal GUI view. It renders the default <a href="../../ui/hud/">HUD</a> and can also be configured by the application.</p></td>
</tr>
<tr class="even">
<td><p>timer</p></td>
<td><p>The application timer; <code>simpleUpdate(tpf)</code> provides the elapsed time per frame for ordinary update logic.</p></td>
</tr>
<tr class="odd">
<td><p>paused</p></td>
<td><p>Boolean is used only internally during runtime to pause/unpause a game. (You need to implement your own isRunning boolean or so.)</p></td>
</tr>
</tbody>
</table>

## SimpleApplication Class

The <code>SimpleApplication</code> class extends <code>LegacyApplication</code> and implements the <code>Application</code> interface. SimpleApplication makes it easy to start writing a game because it adds typical functionality:

- First-person (fly-by) camera

- Scene graph that manages your models in the rendered 3D scene.

- Useful default input mappings (details below.)

Additional to the functionality that Application brings, SimpleApplication offers the following methods and fields that can be used, for example, inside the `simpleInitApp()` method:

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 75%" />
</colgroup>
<thead>
<tr class="header">
<th>SimpleApplication Class Field</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>rootNode<br />
getRootNode()</p></td>
<td><p>The root node of the scene graph. Attach a <a href="../../scene/spatial/">Spatial</a> to the rootNode and it appears in the 3D scene.</p></td>
</tr>
<tr class="even">
<td><p>guiNode<br />
getGuiNode()</p></td>
<td><p>Attach flat GUI elements (such as <a href="../../ui/hud/">HUD</a> images and text) to this orthogonal GUI node to make them appear on the screen.</p></td>
</tr>
<tr class="odd">
<td><p>flyCam<br />
getFlyByCamera()</p></td>
<td><p>The default first-person fly-by camera control. This default camera control lets you navigate the 3D scene using the preconfigured WASD and arrow keys and the mouse.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 75%" />
</colgroup>
<thead>
<tr class="header">
<th>SimpleApplication Method</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>setDisplayFps(false);</p></td>
<td><p>A default SimpleApplication displays the framerate (frames per second) on the screen. You can choose to deactivate the FPS display using this command.</p></td>
</tr>
<tr class="even">
<td><p>setDisplayStatView(false);</p></td>
<td><p>A default SimpleApplication displays mesh statistics on the screen using the com.jme3.app.StatsView class. The information is valuable during the development and debugging phase, but for the release, you should hide the statistics HUD.<br />
<strong>*Note:</strong> There is a dark quad behind the stats. Each letter displayed in the stats is a quad. Each quad has 4 vertexes and 2 triangles.<br />
</p>
<p>456/2 = 228<br />
912/4 = 228</p>
<p>This means if you display stats, there will be 456 triangles and 912 vertices showing in the stats view in addition to anything you add yourself.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 40%" />
<col style="width: 60%" />
</colgroup>
<thead>
<tr class="header">
<th>SimpleApplication Interface</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>public void simpleInitApp()</p></td>
<td><p>Override this method to initialize the game scene. Here you load and create objects, attach Spatials to the rootNode, and bring everything in its starts position. See also <a href="../state/application_states/">Application States</a> for best practices.</p></td>
</tr>
<tr class="even">
<td><p>public void simpleUpdate(float tpf)</p></td>
<td><p>Override this method to hook into the <a href="../update_loop/">update loop</a>, all code you put here is repeated in a loop. Use this loop to poll the current game state and respond to changes, or to let the game mechanics generate encounters and initiate state changes. Use the float <code>tpf</code> as a factor to time actions relative to the <em>time per frame</em> in seconds: <code>tpf</code> is large on slow PCs, and small on fast PCs.<br />
For more info on how to hook into the update loop, see <a href="../state/application_states/">Application States</a> and <a href="../../scene/control/custom_controls/">Custom Controls</a>.</p></td>
</tr>
<tr class="odd">
<td><p>public void simpleRender(RenderManager rm)</p></td>
<td><p><strong>Optional:</strong> Advanced developers can override this method if the need to modify the frameBuffer and scene graph directly.</p></td>
</tr>
</tbody>
</table>

!!! tip
    Use `app.setShowSettings(true);` to present the user with a splashscreen and the built-in display settings dialog when starting the game; or use `app.setShowSettings(false);` to hide the built-in screen (in this case, you may want to provide a custom splashscreen and settings panel). Set this boolean before calling `app.start()` in the `main()` method of the SimpleApplication. See also <a href="../../system/appsettings/" class="xref page">AppSettings</a>.

## Default Input Mappings

The following default navigational input actions are mapped by the default `flyCam` control in a SimpleApplication: You can use these mappings for debugging and testing until you implement custom [input handling](../input/input_handling.md).

| Key        | Action                                                                        |
|------------|-------------------------------------------------------------------------------|
| KEY_ESCAPE | Quits the game by calling `app.stop()`                                        |
| KEY_C      | Debug key: Prints camera position, rotation, and direction to the out stream. |
| KEY_M      | Debug key: Prints memory usage stats the out stream.                          |
| F5         | Hides or shows the statistics the bottom left.                                |

As long as the `flyCam` is enabled, the following so-called “WASD” inputs, including MouseLook, are available:

| Camera Motion          | Key or Mouse Input                                        |
|------------------------|-----------------------------------------------------------|
| Move Forward           | KEY_W                                                     |
| Move Left (Strafe)     | KEY_A                                                     |
| Move Backward          | KEY_S                                                     |
| Move Right (Strafe)    | KEY_D                                                     |
| Move Vertical Upward   | KEY_Q                                                     |
| Move Vertical Downward | KEY_Z                                                     |
| Rotate Left            | KEY_LEFT, or move mouse horizontally left (-x)            |
| Rotate Right           | KEY_RIGHT, or move mouse horizontally right (+x)          |
| Rotate Up              | KEY_UP, or move mouse vertically forward (+y)             |
| Rotate Down            | KEY_DOWN, or move mouse vertically backward (-y)          |
| Rotate                 | BUTTON_LEFT, or hold left mouse button and drag to rotate |
| Zoom In                | AXIS_WHEEL, or scroll mouse wheel backward                |
| Zoom Out               | AXIS_WHEEL, or scroll mouse wheel forward                 |

## Defaults and Customization

By default, a SimpleApplication displays Statistics (`new StatsAppState()`), has debug output keys configured (`new DebugKeysAppState()`), and enables the flyCam (`new FlyCamAppState()`). You can customize which you want to reuse in your SimpleApplication.

The following example shows how you can remove one of the default AppStates, in this case, the FlyCamAppState:

- Either, in your application’s constructor, you create the SimpleApplication with only the AppStates you want to keep:

<!-- -->

    public MyApplication() {
      super( new StatsAppState(), new DebugKeysAppState() );
    }

- Or, in the `simpleInitApp()` method, you remove the ones you do not want to keep:

<!-- -->

      public void simpleInitApp() {
        stateManager.detach( stateManager.getState(FlyCamAppState.class));
        ...
