# Shadows, post-processing and particles

A light does not cast visible shadows automatically. Choose a shadow renderer or filter appropriate to the light type and target hardware, attach it to the viewport, and configure which objects cast or receive shadows. Shadows cost GPU time and memory; start with a modest resolution and measure on target devices.

A `FilterPostProcessor` groups screen-space effects such as bloom, tone mapping and color correction. Order matters: each filter consumes the result of the previous one. HDR environments can have a wide range of brightness, so use a suitable tone-mapping workflow and verify colors on the target display.

`ParticleEmitter` creates effects such as sparks or smoke using many short-lived particles. Set sensible limits and reuse emitters rather than creating an unbounded number. Transparency, shadows and post effects can be particularly expensive on mobile devices.

Explore the corresponding examples in `jme3-examples` and the [post-processing API](https://javadoc.jmonkeyengine.org/com/jme3/post/package-summary.html).
