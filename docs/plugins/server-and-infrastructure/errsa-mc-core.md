# ERRSA-MC-Core

<div class="errsa-plugin-role-tags md-tags" data-root="../../../assets/wiki-sync/" data-plugin="ERRSA-MC-Core" data-server="survival" aria-live="polite"></div>

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="ERRSA-MC-Core" data-server="survival" aria-live="polite"></div>

**Primary Server · Paper** · [Proxy Server · ERRSA Velocity Core](../proxy/errsa-velocity-core.md)

## What Is ERRSA-MC-Core?

ERRSA-MC-Core provides ERRSA-specific commands, links, diamond selling, tutorial access, and server reset information.

## ERRSA's Use

ERRSA uses this custom plugin for community commands and integration with Essentials events and moderation messaging. Its Wiki Sync module publishes the Primary inventory to `survival.json` on startup. [ERRSA Velocity Core](../proxy/errsa-velocity-core.md) publishes the proxy inventory separately.

## Dependencies

- [EssentialsX](essentials.md)
- [Vault](vault.md)


---

!!! note "Essentials API dependency"
    EssentialsX is used for ban/kick-related events and Discord messaging.

---

??? note "Common Commands"

    Commands, permissions, and staff access are populated from Wiki Sync.

    <div class="errsa-plugin-commands" data-root="../../../assets/wiki-sync/" data-plugin="ERRSA-MC-Core" data-server="survival" aria-live="polite">Loading synced commands…</div>

---

??? note "ERRSA Configuration"

    | Setting / Area | ERRSA Value | Purpose |
    |---|---|---|
    | Diamond sell price | `$50` | Set the `/sell` value for diamonds |
    | Discord link | Configured ERRSA invite | Provide `/discord` with the current community invite |
    | Feedback form | Configured Fillout form | Route `/feedback` to the current server feedback form |
    | Report form | Configured Fillout form | Route `/report` to the current server report form |
    | Website | ERRSA Minecraft Handbook | Provide the current staff/community website link |
    | Map | ERRSA map page | Provide the current web map link |
    | Reset date | `August 2027` | Display the currently configured reset target |
    | Reset cycle | `3` | Display the configured reset cycle |

    !!! info "Production configuration"
        These values were verified against the current `ERRSA-MC-Core` production config. The current file does not contain the older tutorial coordinates previously documented on this page, so those coordinates were removed rather than assumed.


---

??? note "Permissions"

    Access is populated from the latest LuckPerms Wiki Sync snapshot.

    <div class="errsa-plugin-permissions" data-root="../../../assets/wiki-sync/" data-plugin="ERRSA-MC-Core" data-server="survival" aria-live="polite">Loading synced permissions…</div>

---

## Related Resources

### Official Resources

- [Plugin Download ↗](https://github.com/DB-ERRSA/ERRSAMCCore/releases){ .md-button .md-button--primary }
- [Plugin Documentation ↗](https://github.com/DB-ERRSA/ERRSAMCCore){ .md-button .md-button--primary }
