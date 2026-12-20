# ERRSA Wiki Sync — startup-only, no Render backend

## Architecture

The **Plugins** directory has a flat **Proxy Server** list and a **Primary Server** list grouped by category. **Plugins → Server Inventory** reads both snapshots. The two servers publish independently at startup through the GitHub Contents API. A push to `main` triggers the Pages build.

| Server | Publisher | Snapshot |
| --- | --- | --- |
| Proxy Server | ERRSA Velocity Core, Wiki Sync module | `docs/assets/wiki-sync/velocity.json` |
| Primary Server | ERRSA-MC-Core, Wiki Sync module | `docs/assets/wiki-sync/survival.json` |

For the bundled Velocity module, check `modules.wiki-sync.enabled` in `plugins/errsa-velocity-core/config.properties` and the destination in `plugins/errsa-velocity-core/wiki-sync/config.properties`. The source default is disabled. A recent capture means a publisher has already supplied data. Check the capture time and startup log before changing anything. Use one publisher per snapshot. No extra JAR is needed for a working Core setup.

## Legacy standalone publishers

The following instructions apply only to servers using the standalone projects in this folder.

### Build (requires JDK 21 and Maven)

From `wiki-sync/paper`: `mvn -B package` → `target/errsa-wiki-sync-paper-1.0.0.jar`.
From `wiki-sync/velocity`: `mvn -B package` → `target/errsa-wiki-sync-velocity-1.0.0.jar`.

Paper targets Paper API `1.21.4-R0.1-SNAPSHOT`. Velocity is built against Velocity API `3.4.0-SNAPSHOT` **without assuming that is your installed proxy version**; the running version is obtained from Velocity at startup. Verify the actual proxy is a compatible Velocity 3.x build before installing. `config version 2.8` alone does not establish its running software version; check Velocity startup log or console `velocity version`.

### Configure GitHub authentication

Create a **fine-grained GitHub personal access token** limited to the **wiki repository only**, with **Contents: read and write**. Avoid broader account/repo access. The token lets a Minecraft server modify repository content; protect its configuration backups and limit who can view Apex files. Do not commit configured tokens into Git. Never include them in public wiki pages.

Install the Paper JAR in Survival `/plugins`, restart to create `plugins/ERRSAWikiSync/config.yml`, edit `github.owner`, `github.repo`, `github.branch` (`main`) and `github.token`, then restart again to publish. Install Velocity JAR in proxy `/plugins`, restart to create `plugins/errsa-wiki-sync/config.properties`, edit `github.owner`, `github.repo`, `github.branch` and `github.token`, then restart again. **Restart only one server at a time during initial configuration.**

Watch logs for `Wiki Sync uploaded ... snapshot to GitHub`. Verify files appear at `docs/assets/wiki-sync/survival.json` and `velocity.json`, then check the live inventory page after the static-site deploy finishes. The plugin sends inventory asynchronously and makes no repeat requests until another restart; network failures are logged and retried only at next startup. Github content conflicts are retried at most twice immediately.

## Scope / accuracy

* Inventory and versions are automatically collected on both servers. Each badge reads only the matching server’s snapshot. Velocity itself is listed as the server software.
* Paper metadata-declared and registered permission nodes are collected, including descriptions/defaults when exposed. These are **not** a complete list of all dynamically checked permissions and defaults are **not actual LuckPerms group grants**.
* Velocity plugin metadata does not provide a complete permission-node inventory. This component lists the plugin IDs/versions but does not invent their nodes.
* `Staff permissions` now renders direct LuckPerms group nodes from Survival startup. The old September 26 export is archived. It shows grants, denies, context and group inheritance nodes, **not effective permissions**, user overrides or resolved wildcards. Velocity group updates are not yet collected; if LuckPerms groups are shared in the same database, ensure Survival loads all relevant groups.
* This inventory page is static and public to anyone with the wiki URL. Do not add secrets, player identifiers, IPs or private role exports to the snapshots.

## Status display notes

The directory reuses the exact `data-plugin` and `data-server` from each guide. Use the Velocity plugin ID on Proxy and the Paper plugin name on Primary. For example, the title InvSee++ uses the Paper name `InvSeePlusPlus`. A missing snapshot leaves status pending. A valid snapshot that omits a plugin marks it missing from that capture.

To add a plugin, follow [the plugin page template](../docs/plugins/template.md). New inventory entries appear in Server Inventory automatically. Adding a guide to the appropriate navigation section also adds its directory entry and inventory link.
