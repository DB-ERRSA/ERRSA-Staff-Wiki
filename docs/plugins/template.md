# Plugin Page Template (Authoring Reference)

## Choose the server

Add the Markdown file to the matching section in `mkdocs.yml`. The directory and inventory links are generated from that navigation and the guide’s status block. A plugin installed on both servers needs two guides. Link them to each other.

| Server | Guide location | Wiki Sync key |
| --- | --- | --- |
| Proxy Server | `docs/plugins/proxy/` | Use the plugin’s **id** from `velocity.json`. |
| Primary Server | An existing category under `docs/plugins/` | Use the exact **name** from `survival.json`. |

The heading can use a friendly name. For example, **InvSee++** uses `data-plugin="InvSeePlusPlus"`. Add a short summary in `docs/assets/plugin-previews.json` using the filename without the extension, prefixed with `proxy/` for Velocity.

## Proxy Server

The Velocity snapshot reports versions. It does not provide Paper command tables or staff role grants. Use [Geyser](proxy/geyser.md) as an example.

```markdown
# ExamplePlugin · Proxy Server

**Velocity**

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="example-id" data-server="velocity" aria-live="polite"></div>

## What Is ExamplePlugin?

Explain what the proxy handles.

## ERRSA's Use

Describe where this plugin fits in a connection or transfer.

## Staff checks

Explain which logs and settings to check.
```

## Primary Server

```markdown
# ExamplePlugin

<div class="errsa-plugin-role-tags md-tags" data-root="../../../assets/wiki-sync/" data-plugin="ExamplePlugin" data-server="survival" aria-live="polite"></div>

<div class="errsa-plugin-status" data-root="../../../assets/wiki-sync/" data-plugin="ExamplePlugin" data-server="survival" aria-live="polite"></div>

## What Is ExamplePlugin?

Explain what the plugin does.

## ERRSA's Use

Explain how ERRSA uses it.

## Dependencies

- [Vault](../server-and-infrastructure/vault.md)

## Required By

- [OtherPlugin](../server-and-infrastructure/other-plugin.md)

---

??? note "Common Commands"

    <div class="errsa-plugin-commands" data-root="../../../assets/wiki-sync/" data-plugin="ExamplePlugin" data-server="survival" aria-live="polite">Loading synced commands…</div>

---

??? note "ERRSA Configuration"

    Document relevant production configuration without secrets.

---

??? note "Permissions"

    <div class="errsa-plugin-permissions" data-root="../../../assets/wiki-sync/" data-plugin="ExamplePlugin" data-server="survival" aria-live="polite">Loading synced permissions…</div>

---

## Related Resources

### Official Resources

- [Plugin Download ↗](https://example.org/download){ .md-button .md-button--primary }
- [Plugin Documentation ↗](https://example.org/docs){ .md-button .md-button--primary }
```

**When adapting:** Keep **Dependencies** and **Required By** only when actual relationships exist. Include **Related Resources** only when you have a verified real resource URL. Keep official buttons consistently named **Plugin Download** and **Plugin Documentation**. For custom plugins without published links, omit the resources heading. Set the `data-plugin` name exactly as reported by Wiki Sync.
