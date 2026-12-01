# Material Definition Properties

In jMonkeyEngine 3, colors and textures are represented as Material objects.

- All Geometries must have Materials. To improve performance, reuse Materials for similar models, don’t create a new Material object for every Geometry. (E.g. use one bark Material for several tree models.)

- Each Material is based on one of jme3’s default Material Definitions (.j3md files) that are included in the engine. Advanced users can create additional custom Material Definitions (see how it’s done in the [jme3 sources](../../getting-started/build_from_sources.md)).

!!! tip
    Find out quickly <a href="../how_to_use_materials/" class="xref page">How to Use Materials</a>, including the most commonly used code samples and RenderStates.  
    Or find more background info on <a href="../material_definitions/" class="xref page">How to use Material Definitions</a>.

## All Materials Definition Properties

This page lists several built-in material definitions and their parameters. For new 3D models, start with [PBR and environment lighting](../../../pbr.md); the tables below cover additional and classic materials. Consult the actual `.j3md` definition for the complete, current parameter list.

!!! tip
    Looks confusing?  
    1) Start with PBR for most 3D assets, or `Unshaded.j3md` for surfaces that should ignore scene lighting. `Lighting.j3md` provides the classic lighting model.  
    2) Use <a href="../../../sdk/material_editing/" class="xref page">the SDK’s visual material editor</a> to try out and save material settings easily.  
    3) The <a href="../../../sdk/code_editor/" class="xref page">SDK’s Palette</a> contains drag&drop code snippets for loading materials.

Most Material parameters are optional. For example, it is okay to specify solely the `DiffuseMap` and `NormalMap` when using `Lighting.j3md`, and leave the other texture maps empty. In this case, you are only using a subset of the possible features, but that’s fine if it already makes in the material look the way that you want. You can always add more texture maps later.

### Unshaded Coloring and Textures

jMonkeyEngine supports illuminated and unshaded Material Definitions.

- Phong Illuminated materials look more naturalistic.

- Unshaded materials look more abstract.

"Unshaded" materials look somewhat abstract because they ignore lighting and shading. Unshaded Materials work even if the scene does not include a light source. These Materials can be single-colored or textured. For example, they are used for cards and tiles, for the sky, billboards and UI elements, for toon-style games, or for testing.

<table>
<caption>Table 1. Standard Unshaded</caption>
<colgroup>
<col style="width: 20%" />
<col style="width: 30%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Definition</th>
<th>Usage</th>
<th>Material Parameters</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Common/MatDefs/Misc/<br />
Unshaded.j3md</p></td>
<td><p>Standard, non-illuminated Materials.</p>
<p>Use this for simple coloring, texturing, glow, and transparency.</p>
<p>See also: <a href="../../../tutorials/beginner/hello_material/">Hello Material</a></p></td>
<td><p><strong>Texture Maps</strong><br />
setTexture("ColorMap", assetManager.loadTexture("name"));<br />
setBoolean("SeparateTexCoord",true);<br />
setTexture("LightMap", assetManager.loadTexture("name"));<br />
<strong>Colors</strong><br />
setColor("Color", ColorRGBA.White);<br />
setBoolean("VertexColor",true);<br />
<strong>Glow</strong><br />
setTexture("GlowMap", assetManager.loadTexture("name"));<br />
setColor("GlowColor", ColorRGBA.White);</p></td>
</tr>
</tbody>
</table>

Table 1. Standard Unshaded

Other useful, but less commonly used material definitions:

<table>
<caption>Table 2. Special Unshaded</caption>
<colgroup>
<col style="width: 20%" />
<col style="width: 25%" />
<col style="width: 55%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Definition</th>
<th>Usage</th>
<th>Material Parameters</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Common/MatDefs/Misc/<br />
Sky.j3md</p></td>
<td><p>A solid sky blue, or use with a custom SkyDome texture.</p>
<p>See also: <a href="../../util/sky/">Sky</a></p></td>
<td><p>setTexture("Texture", assetManager.loadTexture("name"));<br />
setBoolean("SphereMap",true);<br />
setVector3("NormalScale", new Vector3f(0,0,0));</p></td>
</tr>
<tr class="even">
<td><p>Common/MatDefs/Terrain/<br />
Terrain.j3md</p></td>
<td><p>Splat textures for, e.g. terrains.</p>
<p>See also: <a href="../../../tutorials/beginner/hello_terrain/">Hello Terrain</a></p></td>
<td><p>setTexture("Tex1", assetManager.loadTexture("name"));<br />
(red)<br />
setFloat("Tex1Scale",1f);<br />
setTexture("Tex2", assetManager.loadTexture("name"));<br />
(green)<br />
setFloat("Tex2Scale",1f);<br />
setTexture("Tex3", assetManager.loadTexture("name"));<br />
(blue)<br />
setFloat("Tex3Scale",1f);<br />
setTexture("Alpha", assetManager.loadTexture("name"));</p></td>
</tr>
<tr class="odd">
<td><p>Common/MatDefs/Terrain/<br />
HeightBasedTerrain.j3md</p></td>
<td><p>A multi-layered texture for terrains.</p>
<p>Specify four textures and a Vector3f describing the region in which each texture should appear:</p>
<p>X = start height,<br />
Y = end height,<br />
Z = texture scale.</p>
<p>Texture regions can overlap.</p>
<p>For example:</p>
<p>Specify a seafloor texture for the lowest areas.</p>
<p>A sandy texture for the beaches.</p>
<p>A grassy texture for inland areas.</p>
<p>A rocky texture for mountain tops.</p></td>
<td><p>setFloat("terrainSize",512f);<br />
setTexture("region1ColorMap", assetManager.loadTexture("name"));<br />
setTexture("region2ColorMap", assetManager.loadTexture("name"));<br />
setTexture("region3ColorMap", assetManager.loadTexture("name"));<br />
setTexture("region4ColorMap", assetManager.loadTexture("name"));<br />
setVector3("region1", new Vector3f(0,0,0));<br />
setVector3("region2", new Vector3f(0,0,0));<br />
setVector3("region3", new Vector3f(0,0,0));<br />
setVector3("region4", new Vector3f(0,0,0));<br />
<strong>Settings for steep areas:</strong><br />
setTexture("slopeColorMap", assetManager.loadTexture("name"));<br />
setFloat("slopeTileFactor",1f);</p></td>
</tr>
<tr class="even">
<td><p>Common/MatDefs/Misc/<br />
Particle.j3md</p></td>
<td><p>Used with texture masks for particle effects, or for point sprites.</p>
<p>The Quadratic value scales the particle for perspective view. (<a href="https://github.com/jMonkeyEngine/jmonkeyengine/blob/master/jme3-core/src/main/java/com/jme3/effect/ParticleEmitter.java">formula</a>)</p>
<p>Does support an optional colored glow effect.</p>
<p>See also: <a href="../../../tutorials/beginner/hello_effects/">Hello Effects</a></p></td>
<td><p>setTexture("Texture", assetManager.loadTexture("name"));<br />
setTexture("GlowMap", assetManager.loadTexture("name"));<br />
setColor("GlowColor", ColorRGBA.White);<br />
setFloat("Quadratic",1f);<br />
setBoolean("PointSprite",true);</p></td>
</tr>
</tbody>
</table>

Table 2. Special Unshaded

### Phong Illuminated

jMonkeyEngine supports illuminated and unshaded Material Definitions.

- Phong Illuminated materials look more naturalistic.

- Unshaded materials look more abstract.

Illuminated materials require a [light source](../light/light_and_shadow.md) added to at least one of their parent nodes! (e.g. rootNode.) Illuminated materials are darker on the sides facing away from light sources. The `Lighting.j3md` definition provides a classic lighting model; see its current parameters in the engine source. Shadows require a compatible shadow renderer or filter and appropriate shadow modes.

<table>
<caption>Table 3. Standard Illuminated</caption>
<colgroup>
<col style="width: 20%" />
<col style="width: 30%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Definition</th>
<th>Usage</th>
<th>Material Parameters</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Common/MatDefs/Light/<br />
Lighting.j3md</p></td>
<td><p>Commonly used Material with Phong illumination.</p>
<p>Use this material together with DiffuseMap, SpecularMap, BumpMap (NormalMaps, ParalaxMap) textures.</p>
<p>Supports shininess, transparency, and plain material colors (Diffuse, Ambient, Specular).</p>
<p>See also: <a href="../../../tutorials/beginner/hello_material/">Hello Material</a></p></td>
<td><p><strong>Texture Maps</strong><br />
setTexture("DiffuseMap", assetManager.loadTexture("name"));<br />
setTexture("NormalMap", assetManager.loadTexture("name"));<br />
setTexture("SpecularMap", assetManager.loadTexture("name"));<br />
setFloat("Shininess",64f);<br />
setTexture("ParallaxMap", assetManager.loadTexture("name"));<br />
setTexture("AlphaMap", assetManager.loadTexture("name"));<br />
setFloat("AlphaDiscardThreshold",0.5f);<br />
setTexture("ColorRamp", assetManager.loadTexture("name"));<br />
<strong>Glow</strong><br />
setTexture("GlowMap", assetManager.loadTexture("name"));<br />
setColor("GlowColor", ColorRGBA.White);<br />
<strong>Performance and quality</strong><br />
setBoolean("VertexLighting",true);<br />
setBoolean("UseVertexColor",true);<br />
<strong>Material Colors</strong><br />
setBoolean("UseMaterialColors",true);<br />
setColor("Diffuse", ColorRGBA.White);<br />
setColor("Ambient", ColorRGBA.White);<br />
setColor("Specular", ColorRGBA.White);<br />
For normal maps, supply appropriate mesh tangents.</p>
<hr />
<span id="_footnotedef_1"></span><span id="_footnotedef_2"></span><span id="_footnotedef_3"></span><span id="_footnotedef_4"></span> Consult the material definition for supported parameters.</td>
</tr>
</tbody>
</table>

Table 3. Standard Illuminated

<table>
<caption>Table 4. Special Illuminated</caption>
<colgroup>
<col style="width: 20%" />
<col style="width: 30%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Definitions</th>
<th>Usage</th>
<th>Material Parameters</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Common/MatDefs/Terrain/<br />
TerrainLighting.j3md</p></td>
<td><p>Same kind of multi-layered splat texture as Terrain.j3md, but with illumination and shading.</p>
<p>Typically used for terrains, but works on any mesh.</p>
<p>For every three splat textures, you need one alpha map.</p>
<p>You can use a total of 11 texture maps in the terrain’s splat texture:</p>
<p>Note that diffuse and normal maps all count against that.</p>
<p>For example:</p>
<p>You can use a maximum of nine diffuse textures, two of which can have normal maps; or, five textures with both diffuse and normal maps.</p></td>
<td><p><strong>Texture Splat Maps</strong><br />
setTexture("DiffuseMap", assetManager.loadTexture("name"));<br />
setFloat("DiffuseMap_0_scale",1f);<br />
setTexture("NormalMap", assetManager.loadTexture("name"));<br />
setTexture("DiffuseMap_1", assetManager.loadTexture("name"));<br />
setFloat("DiffuseMap_1_scale",1f);<br />
setTexture("NormalMap_1", assetManager.loadTexture("name"));<br />
setTexture("DiffuseMap_2", assetManager.loadTexture("name"));<br />
setFloat("DiffuseMap_2_scale",1f);<br />
setTexture("NormalMap_2", assetManager.loadTexture("name"));<br />
setTexture("DiffuseMap_3", assetManager.loadTexture("name"));<br />
setFloat("DiffuseMap_3_scale",1f);<br />
setTexture("NormalMap_3", assetManager.loadTexture("name"));<br />
etc, up to 11.<br />
<strong>Alpha Maps</strong><br />
setTexture("AlphaMap", assetManager.loadTexture("name"));<br />
setTexture("AlphaMap_1", assetManager.loadTexture("name"));<br />
setTexture("AlphaMap_2", assetManager.loadTexture("name"));<br />
<strong>Glowing</strong><br />
setTexture("GlowMap", assetManager.loadTexture("name"));<br />
setColor("GlowColor", ColorRGBA.White);<br />
<strong>Miscellaneous</strong><br />
setColor("Diffuse", ColorRGBA.White);<br />
setColor("Ambient", ColorRGBA.White);<br />
setFloat("Shininess",64f);<br />
setColor("Specular", ColorRGBA.White);<br />
setTexture("SpecularMap", assetManager.loadTexture("name"));<br />
setBoolean("useTriPlanarMapping",true);<br />
setBoolean("isTerrainGrid",true);</p></td>
</tr>
<tr class="even">
<td><p>Common/MatDefs/Misc/<br />
reflect.j3md</p></td>
<td><p>Environment reflection using a cube map.</p></td>
<td><p>setTexture("CubeMap", cubeMap);</p></td>
</tr>
</tbody>
</table>

Table 4. Special Illuminated

### Other: Test and Debug

<table>
<caption>Table 5. Testing</caption>
<colgroup>
<col style="width: 20%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Definition</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>Common/MatDefs/Misc/<br />
ShowNormals.j3md</p></td>
<td><p>A color gradient calculated from the model’s surface normal’s. You can use this built-in material to debug the generation of normal’s in meshes, to preview models that have no material and no lights, or as fall-back default material. This built-in material has no parameters.</p></td>
</tr>
</tbody>
</table>

Table 5. Testing

## RenderStates

<table>
<caption>Table 6. Transparency</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Option</th>
<th>Description</th>
<th>Example</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>getAdditionalRenderState().<br />
setBlendMode(BlendMode.Off);</p></td>
<td><p>This is the default, no transparency.</p></td>
<td><p>Use for all opaque objects like walls, floors, people…</p></td>
</tr>
<tr class="even">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.Alpha);</p></td>
<td><p>Interpolates the background pixel with the current pixel by using the current pixel’s alpha.</p></td>
<td><p>Use this for normal every-day translucency: Frosted window panes, ice, glass, alpha-blended vegetation textures…</p></td>
</tr>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setDepthWrite(false);</p></td>
<td><p>Disables writing of the pixel’s depth value to the depth buffer.</p></td>
<td><p>Use this on Materials if you have several transparent/translucent objects obscuring one another, but you want to see through both.</p></td>
</tr>
<tr class="even">
<td><p>mat.setFloat("AlphaDiscardThreshold", 0.5f)</p></td>
<td><p>Enables Alpha Testing with a "AlphaDiscardThreshold" in the AlphaMap.</p></td>
<td><p>Activate Alpha Testing for (partially) <strong>transparent</strong> objects such as foliage, hair, etc.</p>
<p>Deactivate Alpha Testing for gradually <strong>translucent</strong> objects, such as colored glass, smoked glass, ghosts.</p></td>
</tr>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.Additive);</p></td>
<td><p>Additive alpha blending adds colors in a commutative way, i.e. the result does not depend on the order of transparent layers since it adds the scene’s background pixel color to the current pixel color. This is useful if you have many transparent textures overlapping and don’t care about the order.</p>
<p><strong>Note:</strong> Viewed in front of a white background, Additive textures become fully transparent!</p></td>
<td><p>This is the default for Particle.j3md-based textures that have a black color background.</p></td>
</tr>
<tr class="even">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.AlphaAdditive);</p></td>
<td><p>Same as "Additive", except first it multiplies the current pixel color by the pixel alpha.</p></td>
<td><p>This can be used for particle effects that have alpha as background.</p></td>
</tr>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.Color);</p></td>
<td><p>Blends by color.</p></td>
<td><p>Generally useless.</p></td>
</tr>
<tr class="even">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.Modulate);</p></td>
<td><p>Multiplies the background pixel by the current pixel.</p></td>
<td><p>?</p></td>
</tr>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.ModulateX2);</p></td>
<td><p>Same as "Modulate", except the result is doubled.</p></td>
<td><p>?</p></td>
</tr>
<tr class="even">
<td><p>getAdditionalRenderState()<br />
.setBlendMode(BlendMode.PremultAlpha);</p></td>
<td><p>Pre-multiplied alpha blending. E.g. if the color of the object has already been multiplied by its alpha, this is used instead of "Alpha" blend mode.</p></td>
<td><p>For use with Premult Alpha textures.</p></td>
</tr>
</tbody>
</table>

Table 6. Transparency

For a partially transparent texture, configure alpha blending on a material that supports the texture parameter:

```java
mat.getAdditionalRenderState().setBlendMode(BlendMode.Alpha);
```

For cutouts, a supported material can instead use `AlphaDiscardThreshold`.

Later, put the Geometry (not the Material!) in the appropriate render queue.

```java
geo.setQueueBucket(Bucket.Translucent);
```

or

```java
geo.setQueueBucket(Bucket.Transparent);
```

<table>
<caption>Table 7. Culling</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Option</th>
<th>Usage</th>
<th>Example</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setFaceCullMode(FaceCullMode.Back);</p></td>
<td><p>Activates back-face culling. Mesh faces that are facing away from the camera are not rendered, which saves time.</p>
<p><strong>Backface culling is activated by default as a major optimization.</strong></p></td>
<td><p>The invisible backsides and insides of models are not calculated.</p></td>
</tr>
<tr class="even">
<td><p>getAdditionalRenderState()<br />
.setFaceCullMode(FaceCullMode.Off);</p></td>
<td><p>No meshes are culled. Both mesh faces are rendered, even if they face away from the camera. Slow.</p></td>
<td><p>Sometimes used to debug custom meshes if you messed up some of the polygon sides, or for special shadow effects.</p></td>
</tr>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setFaceCullMode(FaceCullMode.Front);</p></td>
<td><p>Activates front-face culling. Mesh faces facing the camera are not rendered.</p></td>
<td><p>No example – Typically not used because you wouldn’t see anything meaningful.</p></td>
</tr>
<tr class="even">
<td><p>getAdditionalRenderState()<br />
.setFaceCullMode(FaceCullMode.FrontAndBack)</p></td>
<td><p>Culls both backfaces and frontfaces.</p></td>
<td><p>Use this as an efficient way to make an object temporarily invisible, while keeping all its other in-game properties (such as node attachment, collision shapes, interactions, etc.) active.</p></td>
</tr>
</tbody>
</table>

Table 7. Culling

<table>
<caption>Table 8. Miscellaneous</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Material Option</th>
<th>Useage</th>
<th>Example</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setColorWrite(false);</p></td>
<td><p>Disable writing the color of pixels.</p></td>
<td><p>Use this together with setDepthWrite(true) to write pixels only to the depth buffer, for example.</p></td>
</tr>
<tr class="even">
<td><p>mat.setBoolean("PointSprite", true);</p></td>
<td><p>Enables the `PointSprite` parameter on a material definition that declares it, such as `Particle.j3md`.</p>
<p>The shader can use the built-in <code>gl_PointCoord</code> when rendering point sprites.</p></td>
<td><p>Point sprites are used internally for hardware accelerated particle effects.</p></td>
</tr>
<tr class="odd">
<td><p>getAdditionalRenderState()<br />
.setPolyOffset(1f, 1f);</p></td>
<td><p>Enable polygon offset.</p></td>
<td><p>Use this when you have meshes that have triangles really close to each over (e.g. <a href="http://en.wikipedia.org/wiki/Coplanarity">Coplanar</a>), it will shift the depth values to prevent <a href="http://en.wikipedia.org/wiki/Z-fighting">Z-fighting</a>.</p></td>
</tr>
</tbody>
</table>

Table 8. Miscellaneous

**Related Links**

- [Developer specification of the jME3 material system (.j3md,.j3m)](material_specification.md)
