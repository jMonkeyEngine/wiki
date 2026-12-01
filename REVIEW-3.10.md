# 3.10 reference review

The imported reference contains 255 articles. Import and link validation alone
are not a 3.10 technical review; the public pages do not display migration
warnings. This log records work in
progress and does not imply that unlisted articles have been reviewed.

Reference engine checkout: `v3.10.0-beta3`, commit
`8eac246644e2df626bf4f0e16be39075dafe2cc3`. Builds and runtime checks use
the Linux Dev Box.

## Release changelog cross-check

The 3.10 changelog was compared with the current navigation and engine source for input, rendering, Native Image and native allocation. The wiki now has dedicated entry points for the virtual gamepad, Khronos neutral tone mapping, the Native Image plugin and SaferAlloc; the existing rendering and lighting guides cover renderer selection and lights. Further changelog items, including platform-specific behavior, still need individual documentation and runtime review. A source comparison is not a substitute for testing on each platform.

| Article | Review evidence and remaining work |
| --- | --- |
| `tutorials/beginner/beginner.md` | Read and updated starter instructions; check linked beginner sequence as the other tutorials are reviewed. |
| `tutorials/beginner/hello_simpleapplication.md` | Read, updated starter instructions and compared `SimpleApplication` and `Box` against engine source. Main sample compiled against beta 3; runtime check pending. |
| `tutorials/beginner/hello_node.md` | Read; checked box dimensions, node lookup and user-data APIs against engine source, and reformatted the original reference tables. Main sample compiled; runtime check pending. |
| `tutorials/beginner/hello_asset.md` | Read and corrected remaining legacy paths and conversion advice. The complete glTF sample ran on the Dev Box with native OpenGL and software rendering. |
| `tutorials/beginner/hello_main_event_loop.md` | Read and corrected update-rate and time-per-frame wording. Main sample compiled; runtime check pending. |
| `tutorials/beginner/hello_input_system.md` | Read and checked input APIs and backend connection-event implementations. Main sample compiled against beta 3; backend/device behavior still needs a runtime check. |
| `tutorials/beginner/hello_material.md` | Read; corrected reversed alpha-channel guidance and resource paths and added a PBR entry point. Main sample compiled; rendering check pending. |
| `tutorials/beginner/hello_audio.md` | Read and compared listener behavior with `AudioListenerState`; checked example audio assets in the test-data artifact. Audio playback needs a runtime check. |
| `tutorials/beginner/hello_effects.md` | Read and checked particle image selection, shader alpha handling and gravity defaults against source. Main sample compiled; rendering check pending. |
| `tutorials/beginner/hellovector.md` | Read and clarified vector addition and the legacy animation helper. The four-class example still needs compilation and rendering checks. |
| `tutorials/beginner/solutions.md` | Read, fixed the fly-camera solution and deprecated box constructor, and clarified example-specific assumptions. Exercise solutions still require individual runtime checks. |
| `tutorials/beginner/what_s_an_ide.md` | Read and updated JDK, dependency and build-tool descriptions while retaining the SDK overview. |
| `sdk/what_s_an_ide.md` | Matched against the duplicate beginner article and applied the same updates with SDK-relative links. |
| `tutorials/beginner/hello_input_system/timekeypressed.md` | Read and corrected frame-rate-dependent movement, conflicting fly-camera controls, multi-key reset and the 512-to-513 heightmap edge. Main sample compiled; interactive runtime check pending. |
| `tutorials/beginner/hello_physics.md` | Read, corrected module setup and obsolete debug instructions. Physics simulation needs a runtime check. |
| `tutorials/beginner/hello_animation.md` | Read, checked composer and debug-state APIs, restored the example model and corrected the layer explanation. Main sample compiled; animation runtime check pending. |
| `tutorials/beginner/hello_picking.md` | Read, checked collision-result sorting and fly-camera behavior, and restored the example model. Main sample compiled; picking runtime check pending. |
| `tutorials/beginner/hello_collision.md` | Read; replaced the obsolete Ogre town download with a procedural room and updated jBullet instructions. Main sample compiled and ran on software OpenGL: the character fell onto the floor. Wall contact, jumping and interactive input remain untested. |
| `tutorials/beginner/hello_terrain.md` | Read and checked heightmap dimensions against `ImageBasedHeightMap` and `TerrainQuad`; updated the example to extend the 512×512 image to 513×513. Main sample compiled; rendering check pending. |
| `core/asset/asset_manager.md` | Read and updated resource roots, loader/locator examples and packaging guidance. Removed obsolete mandatory SDK and `.j3o` conversion instructions; verify the remaining illustrative snippets with real assets. |
| `core/app/simpleapplication.md` | Read and compared the class hierarchy and methods with source; corrected application-state and asset-root guidance, removed references to unavailable methods, and fixed the sample import. Example compilation and individual input mappings remain to check. |
| `core/app/update_loop.md` | Read and compared the update order with `SimpleApplication`; corrected shutdown and rendering descriptions. |
| `core/app/statsview.md` | Read and replaced obsolete universal performance limits and fixed overlay-baseline and asset-lifetime advice. Counters have not been validated against every renderer. |
| `core/app/state/application_states.md` | Read and checked the state manager and base-state APIs; corrected disabled-update, initialization, thread-ownership and example code guidance. The two state examples compile; lifecycle runtime checks remain. |
| `core/scene/control/custom_controls.md` | Read and checked `Control`, `AbstractControl` and `JmeCloneable` against source. Corrected lifecycle and cloning guidance and replaced the invalid legacy example. Main example compiled; cloning and serialization checks remain. |
| `core/scene/spatial.md` | Read and checked spatial hierarchy, geometry cloning, supported user data and culling defaults against source; corrected outdated animation and culling claims. Multi-instance asset behavior still needs runtime checks. |
| `core/scene/3d_models.md` | Read and updated resource paths and optional `.j3o` conversion. The illustrative model path still requires an actual asset. |
| `core/scene/mesh.md` | Read and checked usage hints, renderer ID and LOD APIs against source; corrected the mesh and transform descriptions. Render-mode examples remain untested. |
| `core/scene/instancednode.md` | Read and checked constructor and grouping methods against source; fixed the protected constructor and attached the node to the scene. Rendering remains untested. |
| `core/scene/traverse_scenegraph.md` | Read and checked traversal defaults against source; corrected visitor and ordering descriptions. Traversal example remains untested. |
| `core/scene/shape/shape.md` | Read and checked shape classes; clarified face culling and parent-relative pivots. Individual mesh examples remain untested. |
| `core/texture/anisotropic_filtering.md` | Read and checked renderer capability and limit handling against source; replaced the blanket desktop-only claim. Device support remains untested. |
| `core/material/normal_types.md` | Read and checked material definitions and glTF importer; fixed the `NormalType` parameter from integer to float and clarified importer behavior. Visual results remain untested. |
| `core/material/material_definitions.md` | Read and checked built-in material parameters against source; corrected PBR guidance, `NormalScale` type, transparency explanation and resource paths. Material rendering remains untested. |
| `core/material/how_to_use_materials.md` | Read and corrected PBR, lighting, tangent, texture-scaling and obsolete alpha-test guidance. Material behavior and visual examples remain untested. |
| `core/material/j3m_material_files.md` | Read and corrected resource paths, a glTF example that used `OgreMeshKey`, and obsolete alpha parameters. Example material loading remains untested. |
| `core/material/materials_overview.md` | Read; added the PBR entry point and corrected unsupported classic-lighting, alpha-test, point-sprite and reflection parameters against source. Some terrain and render-state examples still need runtime checks. |
| `core/renderer/jme3_renderbuckets.md` | Read and checked translucent-bucket ownership against source; softened the claim that every filter stack requires a translucent filter. Effect ordering remains untested. |
| `core/renderer/camera.md` | Read and checked camera and fly-camera APIs; corrected nonexistent methods and the AppState/controller distinction. Chase-camera behavior remains untested. |
| `core/input/mouse_picking.md` | Read and clarified held-button analog callbacks and cursor capture. Interactive picking remains untested. |
| `core/gui/topic_gui.md` | Read and updated the overview to recommend Lemur and link community UI modules. |
| `core/gui/nifty_gui.md` | Read and corrected dependency and starting-screen guidance. External documentation and example links remain to be checked. |
| `core/gui/nifty_gui_best_practices.md` | Read and corrected the XML schema namespace/location pair against Nifty's schema; checked validation and debug methods in the 1.4.3 artifact. IDE completion and runtime validation remain untested. |
| `core/gui/nifty_gui_overlay.md` | Read and updated module setup and fly-camera wording. UI behavior remains untested. |
| `core/gui/nifty_gui_projection.md` | Read and compared framebuffer and material setup with `TestNiftyToMesh`; corrected obsolete APIs and parameter name. Rendering and pointer integration remain untested. |
| `core/gui/nifty_gui_popup_menu.md` | Read and fixed a missing semicolon; Nifty event handling and the complete application-specific example remain untested. |
| `core/vr/virtualreality.md` | Read and retained the community OpenXR entry point while removing the deprecated legacy guidance. Module compatibility remains untested. |
| `core/shader/shader_primer.md` | Replaced the old video list with a written introduction and links to the material and shader references. |
| `core/anim/animation.md` | Replaced an empty legacy stub with an introduction based on the `AnimComposer` and `SkinningControl` APIs; the full animation tutorial supplies the compiled example. |
| `core/animation/animation_new.md` | Read and corrected rigging, composer placement and optional conversion guidance. Layer and sequence snippets still need runtime checks. |
| `core/animation/animation.md` | Review in progress: identified the legacy API and pointed new projects to the current guide. The Oto legacy asset and control loaded on the Dev Box; remaining historical examples still need checking. |
| `core/app/state/screenshots.md` | Read and checked default output location against `ScreenshotAppState`; mobile and simulator capture remain untested. |
| `core/effect/fade.md` | Read and checked `FadeFilter` duration and API against source; rendering remains untested. |
| `core/effect/water.md` | Read and checked `SimpleWaterProcessor` methods against source; corrected the nonexistent light-direction method and water-depth explanation. Rendering remains untested. |
| `core/renderer/remote-controlling_the_camera.md` | Read and corrected the control lookup against the `CameraControl` API; cinematic playback remains untested. |
| `core/util/sky.md` | Read and corrected resource, texture-size and legacy link guidance; sky rendering remains untested. |
| `core/cinematic/motionpath.md` | Read and checked `MotionPath` and `MotionEvent` APIs; corrected motion ownership, spline guidance and listener output. Playback remains untested. |
| `core/math/quaternion.md` | Read and checked quaternion and spatial APIs against source. Fixed invalid axes and rotation matrix, transform refresh, and a `slerp` example that did not compile. Dev Box checks passed for the basis, world transform and interpolation. |
| `core/math/matrix.md` | Read and corrected the inverse identity, Rodrigues matrix, rotation condition and homogeneous translation matrix. |
| `core/light/light_and_shadow.md` | Read; checked light scope, ambient shading, shadow APIs and SSAO package against source. Added global-light guidance and fixed the conflicting shadow example. Rendering and shadow-mode behavior still need runtime checks. |
| `core/export/save_and_load.md` | Read; corrected optional `.j3o` conversion, resource-key wording, supported serialization types and the `readSavable` cast. A Dev Box round trip preserved a node, geometry and integer user data; custom classes and textures remain untested. |
| `physics/physics.md` | Read; corrected module setup, obsolete debug instructions, shape-factory return types, force clearing and timestep claims. Collision-shape behavior and remaining physics claims still need technical and runtime checks. |
| `documentation.md` | Read and updated the installation overview to recommend the starter and identify the SDK as optional. Forum and community links were not independently checked. |
| `tutorials/concepts/multi-media_asset_pipeline.md` | Read and updated the outdated asset, glTF and optional `.j3o` workflow while retaining the pipeline topics. Platform packaging still needs practical checks. |
| `tutorials/concepts/faq.md` | Review in progress: corrected the false mandatory `.j3o` advice. The rest of the FAQ remains to be reviewed. |
| `sdk/asset_packs.md` | Review in progress: removed a corrupted legacy format list. The SDK asset-pack workflow and publishing claims still require verification against the SDK. |
| `core/app/multithreading.md` | Read; corrected executor, cancellation, scene-thread ownership and deadlock explanations and fixed the typed Future example. The pathfinding snippets are illustrative and require application-specific types. |

| `physics/control/walking_character.md` | Read; replaced obsolete Ogre level loading, restored the actual legacy Oto asset and corrected physics-step movement, slope units, ducking and press-only actions against jBullet source. This is an excerpt-based legacy tutorial: bone names and interactive character behavior remain untested. |

| `physics/bullet_pitfalls.md` | Read; corrected broken link markup and qualified backend-specific tunneling, sweep and overlap advice. The reported behaviors need reproduction for individual physics modules. |
| `physics/bullet_multithreading.md` | Read and checked jBullet scheduling and default mode against `BulletAppState`; clarified synchronization and that multiple spaces are not a guaranteed performance improvement. Parallel behavior remains untested. |

| `physics/collision/physics_listeners.md` | Read and checked jBullet tick registration and collision event types against source; corrected claims that impulses must use tick listeners, callback annotation and nullable Spatial examples. Collision behavior and callback threading remain untested. |

| `physics/control/softbody.md` | Read; identified the entire implementation as an unfinished historical fork, clearly labeled its examples and linked to the community catalog. Current Minie API and platform support still require independent review. |

| `physics/control/ragdoll.md` | Read and compared the limb example with `TestRagDoll` and jBullet `PhysicsSpace.addAll`; fixed radius, axis, visibility and force application. DynamicAnimControl configuration and interactive simulation still need verification. |

| `physics/control/vehicles.md` | Read against `TestPhysicsCar`; removed duplicated control construction and corrected the nonexistent VehicleNode and visible chassis claims. Interactive driving and suspension behavior still need a runtime check. |

| `physics/joint/hinges_and_joints.md` | Read and checked the hinge constructor against the engine example; clarified its rigid bodies, rotation axis, example-only helper and motor reversal. Simulation remains untested. |

| `core/input/input_handling.md` | Read and checked triggers, mouse directions and event semantics against InputManager and FlyByCamera; removed nonexistent joystick constants and linked device-specific mapping guidance. Hardware and backend behavior remain untested. |

| `core/input/combo_moves.md` | Read against the example helper classes; identified them as sample code, corrected final-state timeout and cast-time descriptions, and fixed priority selection for nonpositive values. Interactive combo recognition remains untested. |

| `networking/networking.md` | Read and compared server, client, serializer and listener APIs against source; fixed checked exceptions, example fields/getter, connection ID lookup, handshake and thread guidance. Actual client-server messaging remains untested. |
| `networking/headless_server.md` | Read; corrected server-mode command syntax and reversed rendering condition. Headless runtime remains untested. |

| `tutorials/concepts/math_primer.md` | Replaced the old video list with a written vector, rotation and ray introduction; linked the detailed math guides. |
| `networking/networking_primer.md` | Replaced the old video list with a written networking overview and links to the detailed SpiderMonkey and headless guides. |

| `sdk/sdk.md`, `sdk/project_creation.md`, `sdk/application_deployment.md`, `sdk/default_build_script.md`, `sdk/android.md`, `sdk/ios.md`, `sdk/sample_code.md` | Replaced SDK-dependent introductory and deployment instructions with code-first starter, Gradle and Java example guidance. Commands follow the previously source-checked 3.10 build guide; release packages remain untested. |

| `tutorials/concepts/best_practices.md`, `tutorials/concepts/terminology.md`, `tutorials/how-to/java/localization.md` | Partial review: replaced SDK-specific or obsolete project and release guidance. Remaining content and examples still require full review. |
| `sdk/model_loader_and_viewer.md` | Partial review: prioritized direct glTF loading and clarified optional SDK conversion. The remaining SDK-specific workflow still requires review. |

Every other migrated article is pending manual review. Additional newly written
3.10 guides also need to be checked, including their platform-specific commands.

## UI, terrain and physics modules

The Lemur introduction follows the official getting-started guide; its Java
snippet compiled on the Linux Dev Box against Lemur 1.16.0 and jMonkeyEngine
3.10.0-beta3, but it has not been run or visually checked. The Blocks reference
links to its project and wiki. The physics comparison distinguishes jBullet,
Minie, JBox2D, Box2D4j and the libGDX native bindings; the 2D integrations have
not been tested in a jMonkeyEngine application.

## Nav Meshes and legacy inventory

The navigation overview and Recast/Detour Java example are grouped under Nav
Meshes. The example was moved from the old contributions directory; its
jNavigation API and 3.10 compatibility have not been tested. The native-binding
build instructions were removed at the user's request.

## Editorial pass

The introductions to project creation, first application, glTF, PBR, input,
rendering, application structure, collision, and several beginner tutorials
were revised for flow and readability. This is an editorial pass over selected
sections, not a completed readability review of every article.

## New 3.10 guides

| Article | Review evidence and remaining work |
| --- | --- |
| `pbr.md` | Read and checked probe tagging, attachment and rebake behavior against engine source; clarified tagging of children added later. Example rendering and device-specific behavior still need checking. |
| `gltf.md` | Read and checked the remote-loading example against `TestGltfLoading`; clarified the starter resource root. The earlier Hello Assets example loaded the same sample on the Dev Box. |
| `rendering.md` | Read and checked renderer constants and display scale behavior against `AppSettings` and the initializer. Added an actionable scale example; device-specific rendering and performance remain untested. |
| `sky.md` | Read and checked the `SkyFactory` overload and HDR loader registration in engine source. HDR loading and probe rendering still need tests on the target platforms. |
| `input.md` | Read and checked joystick axis mappings, haptic parameter order and virtual joystick modes against the engine interfaces. Hardware vibration and mobile auto-mode still need device tests. |
| `application.md` | Read against the initializer layout and `SimpleApplication` source. The introductory code uses the same APIs as the compiled beginner example; running the generated launchers remains to be checked. |
| `building.md` | Updated against Initializer commit `48c7af613dfb02190922caab5925ff8e494e5296`, its generated templates and libJGLIOS 0.10. Generated desktop and mobile project configurations were inspected on the Dev Box; the generated desktop project compiled and `stageDesktopRelease` succeeded. Conveyor packages, Android releases and signed iOS builds remain untested. |
