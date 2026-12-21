# Floodgate · Proxy Server

**Velocity** · [Primary Server · Floodgate](../server-and-infrastructure/floodgate.md)

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="floodgate" data-server="velocity" aria-live="polite"></div>

## What Is Floodgate?

Handles Bedrock identity and authentication at the proxy alongside [Geyser](geyser.md).

## ERRSA's Use

If a Bedrock login fails, check whether the attempt reaches Velocity and whether authentication succeeds. If login succeeds but registration fails, check the identity received by the Primary server and [PlayerInitialization](../server-and-infrastructure/playerinitialization.md).


---

## Related Resources

### Official Resources

- [Plugin Download ↗](https://geysermc.org/download/?project=floodgate){ .md-button .md-button--primary }
- [Plugin Documentation ↗](https://geysermc.org/wiki/floodgate/){ .md-button .md-button--primary }
