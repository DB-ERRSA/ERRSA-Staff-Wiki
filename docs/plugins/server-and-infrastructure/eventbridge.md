# EventBridge

<div class="errsa-plugin-role-tags md-tags" data-root="../../../assets/wiki-sync/" data-plugin="EventBridge" data-server="survival" aria-live="polite"></div>

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="EventBridge" data-server="survival" aria-live="polite"></div>

**Primary Server · Paper** · [Proxy Server · EventBridge](../proxy/eventbridge.md)

## What Is EventBridge?

EventBridge manages cross-server events, scheduling, player registration,
and game integrations across the ERRSA network. Its public API allows
developers to create independent game add-ons without modifying the
core plugin.

## ERRSA's Use

ERRSA uses EventBridge to manage server navigation, event creation, scheduling, player signups, destination access, and automated game operations across the network.

EventBridge also supports independently developed game add-ons, allowing ERRSA to expand its event offerings without modifying the core infrastructure.


---

??? note "Common Commands"

    Commands, permissions, and staff access are populated from Wiki Sync. Manual mappings are used only when a plugin does not expose a reliable command-permission relationship.

    <div class="errsa-plugin-commands" data-root="../../../assets/wiki-sync/" data-plugin="EventBridge" data-server="survival" aria-live="polite">Loading synced commands…</div>

---

??? note "ERRSA Configuration"

    | Setting / Area | ERRSA Value | Purpose |
    |---|---|---|
    | Legacy forced event world | Disabled | Use destination-based navigation instead of forced join placement |
    | Main destinations | Survival, Creative, Legacy Lake, Build Workshop | Expose primary server destinations in `/servers` |
    | Workshop visibility | `ACCESS_ONLY` | Keep the staff build world out of public navigation |
    | Event destinations | Lobby open; Hunger Games/Spleef closed | Keep event choices visible while controlling availability |
    | Backup destination | Sandbox | Expose the backup/test destination when appropriate |
    | Kick hub | `main` | Return players to the main server when using hub fallback behavior |

    !!! info "Production configuration"
        Values below were verified against the current production plugin configuration. Credentials, API keys, tokens, and other secrets are intentionally omitted.

---

??? note "Permissions"

    Access shown below is derived from the latest LuckPerms snapshot. Wildcards and inherited groups are included automatically.

    <div class="errsa-plugin-permissions" data-root="../../../assets/wiki-sync/" data-plugin="EventBridge" data-server="survival" aria-live="polite">Loading synced permissions…</div>

---

## Related Resources

- [Developer SDK & Add-on Documentation](https://github.com/DB-ERRSA/EventBridge-Addons)

### Official Resources

- [Plugin Download ↗](https://github.com/DB-ERRSA/EventBridge/releases/latest){ .md-button .md-button--primary }
- [Plugin Documentation ↗](https://github.com/DB-ERRSA/EventBridge){ .md-button .md-button--primary }
