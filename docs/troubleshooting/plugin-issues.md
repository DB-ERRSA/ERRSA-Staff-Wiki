---
tags:
  - MOD
  - ADMIN
  - DEV
  - SERVER LEAD
---

# Plugins & integrations

Start with the affected feature. Use the [plugin directory](../plugins/index.md) to find commands and documentation or [check a connected service](#q100).

[← All troubleshooting guides](index.md){ .md-button .trouble-guide-back } &nbsp; [Quick reference ↓](#where-to-look)

<div id="guide" class="trouble-wizard" data-start="q95" hidden aria-label="Plugins &amp; integrations">
  <div class="trouble-wizard__top"><span class="trouble-wizard__eyebrow">Plugins &amp; integrations</span><span class="trouble-wizard__progress"></span></div>
  <div class="trouble-wizard__content" aria-live="polite"></div>
  <div class="trouble-wizard__footer"><button type="button" class="trouble-wizard__back">← Previous question</button><button class="trouble-wizard__restart" type="button"><img class="trouble-refresh-icon" src="../../assets/images/refresh.svg" alt="" width="18" height="18">Start over</button></div>
</div>

## Where to look

Open a topic to see every answer and its staff references.

<div class="trouble-find" hidden><input type="search" aria-label="Search this guide" placeholder="Search this guide"><span aria-live="polite"></span></div>

<details class="trouble-case" id="q95" markdown="1">
<summary>95 · Plugins and integrations</summary>

**What type of issue are you experiencing?**

Identify the affected server or service, expected and actual behavior and first occurrence. Review the Changelog and establish whether the problem is reproducible.

> **Important**<br>
> Avoid live configuration changes, plugin reloads or server restarts solely to diagnose an unidentified issue. If data or access is at risk, alert a Developer and Server Lead immediately.

[A. Unsure which plugin controls a command or feature](#q96){ .route }

[B. Command, menu or feature malfunctioning](#q97){ .route }

[C. Plugin failed to load or stopped working after an update](#q98){ .route }

[D. Console errors or warnings](#q99){ .route }

[E. External service or integration malfunctioning](#q100){ .route }

[F. Suspected plugin performance issue](common-issues.md#q48){ .route }

[G. Plugin granting or denying incorrect permissions](permissions.md#q89){ .route }

[H. Potential exploit or data loss](#q101){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Staff → Developer

**References** · [Plugin directory](../plugins/index.md) · [Tools](../tools/index.md) · [Developer troubleshooting guide](../learning/developers/mod5.md) · [Changelog](../changelog/releases.md)

</div>

</details>

<details class="trouble-case" id="q96" markdown="1">
<summary>96 · Plugin identification</summary>

**What information do you have about the affected feature?**

> **Important**<br>
> Several plugins may contribute to one feature. The plugin reporting the error may depend on the component that failed.

<div class="trouble-option" id="q96-a" markdown="1">

**A. You know the command**

1. Search the Staff Wiki for the command. Review **Common Commands** on likely plugin pages.
2. Check official documentation if needed. Ask a Developer if ownership remains unclear.

</div>

<div class="trouble-option" id="q96-b" markdown="1">

**B. You know the feature**

1. Start with Server Fundamentals, Module 4. Browse the Plugin Directory by category.
2. Review **What Is** and **ERRSA’s Use** on likely pages. Check related plugins and dependencies.

</div>

<div class="trouble-option" id="q96-c" markdown="1">

**C. You know the plugin and need technical details**

1. Open its wiki page. Review configurations, commands, permissions and dependencies.
2. Check linked official documentation. For internally developed plugins, review the appropriate GitHub repository if authorized.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · All staff → Developer if unresolved

**References** · [Plugin directory](../plugins/index.md) · [Gameplay systems](../learning/fundamentals/mod4.md) · [Plugin management](../learning/developers/mod2.md) · [Plugin development](../learning/developers/mod3.md) · [GitHub](../tools/github/index.md)

</div>

</details>

<details class="trouble-case" id="q97" markdown="1">
<summary>97 · Plugin functionality</summary>

**How is the plugin malfunctioning?**

<div class="trouble-option" id="q97-a" markdown="1">

**A. A command or menu does not respond**

1. Check usage and player requirements. Determine whether other players are affected.
2. Document the steps to reproduce the failure and escalate to a Developer.

</div>

<div class="trouble-option" id="q97-b" markdown="1">

**B. A feature behaves differently than expected**

1. Confirm intended behavior on the plugin page. Review its documented settings.
2. Compare expected and actual results. Identify conditions that trigger the issue and escalate to a Developer.

</div>

[C. A command or feature produces an internal error](#q99-b){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify installation and enablement on the right server. Review console output and historical logs.
- Check configurations, dependencies, compatibility and conflicts. Consult official documentation and known issues.
- Reproduce safely on the Testing Server. For internal plugins, review the relevant source and recent GitHub changes.

**Handled by** · Moderator → Developer

**References** · [Plugin management](../learning/developers/mod2.md) · [Plugin development](../learning/developers/mod3.md) · [Developer troubleshooting guide](../learning/developers/mod5.md) · [Testing Server](../learning/developers/mod5.md#using-the-testing-server)

</div>

</details>

<details class="trouble-case" id="q98" markdown="1">
<summary>98 · Plugin startup and compatibility</summary>

**When did the plugin stop functioning?**

<div class="trouble-option" id="q98-a" markdown="1">

**A. After installing a new plugin**

1. Confirm installation on the correct server. Check server software, Minecraft version and Java runtime compatibility.
2. Verify required dependencies and review startup logs for initialization errors.

</div>

<div class="trouble-option" id="q98-b" markdown="1">

**B. After updating an existing plugin**

1. Review release notes, breaking changes and new configuration requirements.
2. Verify dependency compatibility. Compare the current configuration with the last working version and review startup errors.

</div>

<div class="trouble-option" id="q98-c" markdown="1">

**C. After a restart without an intentional plugin change**

1. Review the complete startup log and check automatic updates.
2. Verify database and external service connectivity. Look for missing, corrupt or incorrectly formatted configuration files.
3. Confirm all required dependencies loaded.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Identify the earliest relevant startup error. Consult official documentation and known issues.
- Reproduce on Test when appropriate. Coordinate required updates, configuration changes or rollbacks with the Server Lead.
- Verify successful initialization after corrective action.

**Handled by** · Developer → Server Lead if necessary

**References** · [Plugin management](../learning/developers/mod2.md) · [Developer troubleshooting guide](../learning/developers/mod5.md) · [Testing Server](../learning/developers/mod5.md#using-the-testing-server)

</div>

</details>

<details class="trouble-case" id="q99" markdown="1">
<summary>99 · Console errors</summary>

**What type of console error is occurring?**

[A. During startup](#q98){ .route }

<div class="trouble-option" id="q99-b" markdown="1">

**B. When performing a specific action**

1. Identify the triggering action. Record the time and affected server.
2. Capture the full error and stack trace in restricted staff storage. Determine whether it is safely reproducible.

</div>

<div class="trouble-option" id="q99-c" markdown="1">

**C. Repeated errors or warnings**

1. Identify the plugin or service and record the frequency.
2. Compare with scheduled tasks and external requests. Determine whether gameplay or performance is affected.

</div>

[D. The error causes a server crash](../documentation/standard-procedures.md#321-server-crashes){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Read the complete error and surrounding messages. Identify relevant exceptions and `Caused by` statements.
- Review historical logs and crash reports using mclo.gs on [Primary](../plugins/server-and-infrastructure/mclogs.md) or [Proxy](../plugins/proxy/mclogs.md), or check Apex Hosting.
- Investigate affected plugins, dependencies and services. Check official documentation, GitHub issues and support resources.
- Reproduce on the Testing Server where appropriate. Assess the cause, frequency and impact before changing anything.

**Handled by** · Admin → Developer → Server Lead if necessary

**References** · [Developer troubleshooting guide](../learning/developers/mod5.md) · [Server operations](../learning/admins/mod5.md) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

### External services

<details class="trouble-case" id="q100" markdown="1">
<summary>100 · External integrations</summary>

**Which external service is experiencing issues?**

> **Important**<br>
> Keep credentials, API keys, webhook URLs, connection strings and sensitive player information out of public channels.

| Service | What to check |
| --- | --- |
| [Discord](../tools/discord/index.md) | Check bot availability, channel permissions, webhook configuration and message delivery. |
| [Power Automate](../tools/power-automate/index.md) | Review flow run history, failed actions, trigger conditions and connection status. |
| [Fillout](../tools/fillout/index.md) | Confirm receipt of the submission. Check integration errors and the intended destination. |
| [MySQL / phpMyAdmin](../tools/phpmyadmin/index.md) | Check database connectivity, affected records and application errors. |
| [Render](../tools/render/index.md) | Review service status, deployment history, logs and resource usage. |
| [GitHub](../tools/github/index.md) | Review repository permissions, commits, workflows and deployments. |
| [Tebex](../tools/tebex/index.md) | Verify transaction history, command delivery and integration errors. |
| [Apex Hosting](../tools/apex-hosting/index.md) | Check server status, resource usage, connectivity and hosting service availability. |

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Identify the last successful step and the system responsible for the next step.
- Compare timestamps and logs across connected services. Verify authorized credentials, permissions and connection configurations where applicable.
- Review recent changes, official documentation and known outages.
- Confirm which actions already completed before retrying a failed process.

**Handled by** · Developer → Server Lead if necessary

**References** · [Tools](../tools/index.md) · [External tools](../learning/developers/mod4.md) · [Discord bot downtime](../documentation/logging-documentation.md#46-discord-bot-downtime)

</div>

</details>

<details class="trouble-case" id="q101" markdown="1">
<summary>101 · Critical plugin issues</summary>

**What type of critical issue has been identified?**

> **Important**<br>
> Notify a Developer and Server Lead immediately. Keep exploit details and sensitive technical information in authorized staff channels.

<div class="trouble-option" id="q101-a" markdown="1">

**A. Potential exploit or duplication bug**

1. Document the circumstances. Preserve timestamps, screenshots and locations. Do not reproduce the exploit on the live server.
2. Follow the Cheating, Hacking, or Exploiting procedure if intentional abuse is suspected.

</div>

<div class="trouble-option" id="q101-b" markdown="1">

**B. Unexpected player data loss or corruption**

1. Identify affected players, missing or corrupted data and the last known correct state.
2. Avoid changing affected records or issuing replacements.

</div>

<div class="trouble-option" id="q101-c" markdown="1">

**C. Severe server instability**

1. Identify the affected server and symptoms. Preserve available console logs and performance reports.
2. Follow the Server Crashes procedure where applicable.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Identify the affected plugin, dependencies and scope. Prioritize preventing further damage or exploitation.
- Preserve logs, configurations and backups. Review recent deployments and changes.
- Reproduce on Test when appropriate. Coordinate corrective action and recovery with the Server Lead.
- Verify resolution, monitor for recurrence and document the incident and changes.

**Handled by** · Developer / Server Lead immediately

**References** · [Server crashes](../documentation/standard-procedures.md#321-server-crashes) · [Cheating, hacking or exploiting](../documentation/standard-procedures.md#326-cheating-hacking-or-exploiting) · [Plugin management](../learning/developers/mod2.md) · [Developer troubleshooting guide](../learning/developers/mod5.md) · [Incident records](../documentation/logging-documentation.md#44-incident-records)

</div>

</details>

## When to escalate

If the issue persists, use the [handoff checklist](index.md#handoff-checklist) and contact the role listed in the answer. Report active data loss, exploits or severe instability to a Developer and Server Lead immediately.
