# Networking

Multiplayer requires decisions about authority, transport, synchronization, security and latency. jMonkeyEngine provides networking APIs, and community modules offer additional approaches. Start by deciding which machine owns each game state and what messages clients are allowed to send; rendering a local scene is not proof that multiplayer state is synchronized.

See the earlier [networking documentation](https://wiki.jmonkeyengine.org/docs/3.9/networking/networking.html), the [networking API](https://javadoc.jmonkeyengine.org/com/jme3/network/package-summary.html), and the [community modules](https://jmonkeyengine.org/library/?q=network) for current integrations. Validate dependencies and security requirements for your target deployment.
