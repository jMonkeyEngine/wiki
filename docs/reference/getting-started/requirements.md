# jMonkeyEngine3 Requirements

This page shows software and hardware requirements from two points of view:

- For the Java developers who create games; and

- For the users (your customers) who play the games that you created.

## For Developers

These are the minimum requirements for developers who create games using the jMonkeyEngine SDK:

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th>Operating system</th>
<th>Mac OS X, Windows, Linux</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Memory (JVM heap size)</p></td>
<td><p>&gt; 40 MB + memory for assets.</p></td>
</tr>
<tr class="even">
<td><p>CPU</p></td>
<td><p>&gt; 1 GHz</p></td>
</tr>
<tr class="odd">
<td><p>Graphic card</p></td>
<td><p>AMD/ATI Radeon 9500, NVIDIA GeForce 5 FX, Intel GMA 4500, or better supporting OpenGL 2.0 or better. (native libraries are included in download)<br />
Mac OS, only OpenGL 3.2 is available; You need to specify OpenGL 3.2 in AppSettings, you can’t use OpenGL 2.0.</p>
<p>All platforms:<br />
If you use the LWJGL3 library (LWJGL2 is default), you need a specific launch argument (-XstartOnFirstThread), and thus can’t use any launchers not using the main thread. Because of this, calls to app.start() hang as it uses the current thread.</p>
<p>See the forum post <a href="https://hub.jmonkeyengine.org/t/lwjgl-v2-versus-v3/42125">LWJGL v2 versus v3</a> for additional details.</p></td>
</tr>
<tr class="even">
<td><p>Java Development Kit</p></td>
<td><p>JDK 7 or higher<br />
Your development team gets the Java Development Kit for free from <a href="http://www.java.com">http://www.java.com</a>.<br />
Mac OS, see <a href="http://support.apple.com/kb/DL1421">apple.com</a>.<br />
At least intermediate Java experience is required.</p></td>
</tr>
</tbody>
</table>

We recommend using the [SDK](../sdk/sdk.md) as game development environment (IDE). However, any third-party Java IDE (and even a text editor and the commandline) will work fine together with the jME framework if you are experienced with the tool of your choice. For requirements of other IDEs, please see the third party’s documentation.

## For Users

These are the minimum requirements for your customers, users who play the games that were created using the jMonkeyEngine3 framework:

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th>Operating system</th>
<th>Mac OS X, Windows, Linux</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Memory (JVM heap size)</p></td>
<td><p>&gt; 10 MB + memory for assets. (models, textures, sounds, etc, of a particular game)</p></td>
</tr>
<tr class="even">
<td><p>CPU</p></td>
<td><p>&gt; 1 GHz</p></td>
</tr>
<tr class="odd">
<td><p>Graphic card</p></td>
<td><p>AMD/ATI Radeon 9500, NVIDIA GeForce 5 FX, Intel GMA 4500, or better supporting OpenGL 2.0 or better. (native libraries are included in download)<br />
Mac OS requires OpenGL 3.2.</p></td>
</tr>
<tr class="even">
<td><p><a href="https://hub.jmonkeyengine.org/t/does-my-phone-meet-the-requirements-necessary-to-run-jmonkeyengine-3/17231">Android Devices</a></p></td>
<td><p>(For mobile games only) Android 2.2 OS, graphics card supporting OpenGL 2</p></td>
</tr>
<tr class="odd">
<td><p>Java Runtime</p></td>
<td><p>Java 5 or higher.<br />
The Java Virtual Machine (JVM) is required to run jME games.<br />
The JVM is often preinstalled, if not, your users get it for free from <a href="http://www.java.com">http://www.java.com</a>.<br />
Mac OS, see <a href="http://support.apple.com/kb/DL1421">apple.com</a>.</p></td>
</tr>
</tbody>
</table>

Make sure to inform your users about these requirements.
