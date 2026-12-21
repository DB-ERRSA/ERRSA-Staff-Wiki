# MiniMOTD

<div class="errsa-plugin-role-tags md-tags" data-root="../../../assets/wiki-sync/" data-plugin="MiniMOTD" data-server="survival" aria-live="polite"></div>

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="MiniMOTD" data-server="survival" aria-live="polite"></div>

**Primary Server · Paper** · [Proxy Server · MiniMOTD](../proxy/minimotd.md)

## What Is MiniMOTD?

MiniMOTD controls how the Minecraft server appears in the multiplayer server list, including its MOTD, icon, and displayed player-count information.

## ERRSA's Use

ERRSA uses MiniMOTD to present consistent server-list branding and status information before a player joins.


## Dependencies

- [Fabric API](https://modrinth.com/mod/fabric-api)

!!! note "Fabric installation only"
    Fabric API is required when running the **Fabric version** of MiniMOTD. It is not a dependency for the Paper or Velocity versions.

---

??? note "Common Commands"

    Commands, permissions, and staff access are populated from Wiki Sync. Manual mappings are used only when a plugin does not expose a reliable command-permission relationship.

    <div class="errsa-plugin-commands" data-root="../../../assets/wiki-sync/" data-plugin="MiniMOTD" data-server="survival" aria-live="polite">Loading synced commands…</div>

---

??? note "ERRSA Configuration"

    | Setting / Behavior | ERRSA Value | Purpose |
    |--------------------|-------------|---------|
    | Server icon | Enabled | Display ERRSA server branding |
    | Custom MOTD | Enabled | Show ERRSA server-list messaging |
    | Displayed max players | `500` | Match ERRSA server presentation |
    | Fake players | Disabled | Do not inflate player counts |
    | Hide player count | Disabled | Show the normal player count |
    | Update checker | Enabled | Surface new releases |

---

??? note "Permissions"

    Access shown below is derived from the latest LuckPerms snapshot. Wildcards and inherited groups are included automatically.

    <div class="errsa-plugin-permissions" data-root="../../../assets/wiki-sync/" data-plugin="MiniMOTD" data-server="survival" aria-live="polite">Loading synced permissions…</div>

---

## Related Resources

### Official Resources

- [Plugin Download ↗](https://modrinth.com/plugin/minimotd){ .md-button .md-button--primary }
- [Plugin Documentation ↗](https://github.com/jpenilla/MiniMOTD/wiki){ .md-button .md-button--primary }
