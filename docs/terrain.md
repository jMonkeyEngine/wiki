# Terrain and outdoor scenes

A large outdoor scene typically combines terrain geometry, materials, a sky, lights and optional vegetation or water. The engine's terrain module supports heightmap-based terrain; load and manage only the detail the player needs. Terrain and physics collision are related but separate: choose a physics module and create appropriate collision shapes when simulation is required.

For an outdoor PBR scene, provide an environment probe as well as direct lighting. See [PBR and environment lighting](pbr.md) and [lights](lights.md). The earlier [terrain guide](https://wiki.jmonkeyengine.org/docs/3.9/core/terrain/terrain.html) covers the terrain APIs in more detail; review its SDK-specific steps against your current tools.
