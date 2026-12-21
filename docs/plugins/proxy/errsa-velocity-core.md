# ERRSA Velocity Core · Proxy Server

**Velocity** · [Primary Server · ERRSA-MC-Core](../server-and-infrastructure/errsa-mc-core.md)

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="errsa-velocity-core" data-server="velocity" aria-live="polite"></div>

## What Is ERRSA Velocity Core?

Runs ERRSA’s proxy integrations, including the Wiki Sync module that publishes this inventory.

## ERRSA's Use

At startup, Wiki Sync reads plugin IDs, names and versions from Velocity and publishes `docs/assets/wiki-sync/velocity.json`. The [server inventory](../live-inventory.md) shows the capture time. The Primary server publishes its own snapshot independently.

---

## Related Resources

### Official Resources

- [Plugin Download ↗](https://github.com/DB-ERRSA/ERRSAMCCore/releases){ .md-button .md-button--primary }
- [Plugin Documentation ↗](https://github.com/DB-ERRSA/ERRSAMCCore){ .md-button .md-button--primary }