# Save and load

jMonkeyEngine's `Savable` system can serialize supported engine objects to its binary format. A loaded `j3o` model is an engine asset, while a save game is application data: decide separately what your game needs to persist and how to evolve that format across releases.

Use `BinaryExporter` and `BinaryImporter` for supported objects, and implement the `Savable` contract for custom objects that need it. Do not assume that a runtime handle, listener, native resource or arbitrary Java object can be serialized. Store player progress in a writable application location rather than inside packaged assets, and handle missing or incompatible save files.

See [BinaryExporter](https://javadoc.jmonkeyengine.org/com/jme3/export/binary/BinaryExporter.html) and the earlier [saving and loading guide](https://wiki.jmonkeyengine.org/docs/3.9/core/export/save_and_load.html).
