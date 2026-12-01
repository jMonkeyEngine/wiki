# Anisotropic Filtering

<a id="anisotropic_filtering"></a>

## Anisotropic Filtering for Textures

Anisotropic filtering is important for desktop games. It sharpens textures that are viewed from an oblique angle. Anisotropy has a performance impact, but the results look much better.

For example:

<img src="../../../../reference-assets/core/_images/texture/anisotropy_example_mifth_01.jpg" style="width:75.0%" alt="anisotropy_example_mifth_01.jpg" />

!!! note
    Support and the maximum anisotropy level depend on the renderer, device and graphics extensions, including on mobile. Check the reported capability and test on your target hardware.

The maximum possible degree of anisotropy depends on the graphics hardware. To determine this limit, simply query the renderer:

```java
Renderer renderer = application.getRenderer();
Integer maxDegree = renderer.getLimits().get(Limits.TextureAnisotropy);
// A renderer that does not report the limit may return null.
```

By default, anisotropic filtering is disabled. To enable it for a specific texture, specify the desired degree of anisotropy in the key used to load the texture. For instance, to load a texture with 8x anisotropic filtering:

```java
TextureKey key = new TextureKey(assetPath);
int degree = 8;
key.setAnisotropy(degree);
Texture texture = assetManager.loadTexture(key);
```

- Specifying `degree = 1` disables anisotropic filtering for the texture.

- Specifying `degree = 0` (the default) causes the loader to apply JME’s global setting.

The global setting defaults to 1, but this can be changed. For instance, to set the global default to 4x filtering:

```java
Renderer renderer = application.getRenderer();
int degree = 4;
renderer.setDefaultAnisotropicFilter(degree);
```
