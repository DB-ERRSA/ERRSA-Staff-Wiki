---
tags:
  - MOD
  - ADMIN
  - DEV
  - SERVER LEAD
---

# Commands & permissions

Check denied commands, missing features and unexpected access. If a command runs but the feature fails, [check plugins and integrations](plugin-issues.md#q95).

[← All troubleshooting guides](index.md){ .md-button .trouble-guide-back } &nbsp; [Quick reference ↓](#access-checks)

<div id="guide" class="trouble-wizard" data-start="q89" hidden aria-label="Commands &amp; permissions">
  <div class="trouble-wizard__top"><span class="trouble-wizard__eyebrow">Commands &amp; permissions</span><span class="trouble-wizard__progress"></span></div>
  <div class="trouble-wizard__content" aria-live="polite"></div>
  <div class="trouble-wizard__footer"><button type="button" class="trouble-wizard__back">← Previous question</button><button class="trouble-wizard__restart" type="button"><img class="trouble-refresh-icon" src="../../assets/images/refresh.svg" alt="" width="18" height="18">Start over</button></div>
</div>

## Access checks

Open a topic to see every answer and its staff references.

<div class="trouble-find" hidden><input type="search" aria-label="Search this guide" placeholder="Search this guide"><span aria-live="polite"></span></div>

<details class="trouble-case" id="q89" markdown="1">
<summary>89 · Commands and permissions</summary>

**What issue is the player or staff member experiencing?**

Record the username, rank or staff role, server, world, exact command, arguments and error. Redact sensitive arguments.

> **Important**<br>
> Do not grant extra permissions or change groups just to test whether a permission is responsible.

[A. Permission denied](#q90){ .route }

[B. Unknown command or missing tab completion](#q91){ .route }

[C. Works in one world or server but not another](#q92){ .route }

[D. Someone has unexpected access](#q93){ .route }

[E. Command executes incorrectly or produces an internal error](plugin-issues.md#q97){ .route }

[F. Unsure which permissions a player or staff member should have](#q94){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Developer

**References** · [Staff permissions](../plugins/staff-permissions.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md) · [Managing permissions](../learning/developers/mod7.md#managing-and-updating-permissions)

</div>

</details>

<details class="trouble-case" id="q90" markdown="1">
<summary>90 · Permission denied</summary>

**Who is receiving the permission-denied message?**

<div class="trouble-option" id="q90-a" markdown="1">

**A. A regular player**

1. Confirm completed registration and check progression rank using `/progression`.
2. Identify the owning plugin and check its required permissions.
3. Escalate to a Developer if the player should have access.

</div>

<div class="trouble-option" id="q90-b" markdown="1">

**B. A staff member**

1. Confirm the staff role. Check Staff Permissions and the plugin page.
2. Determine whether access should be direct or inherited. Verify the intended server and world.
3. Escalate unexpected denials to a Developer.

</div>

<div class="trouble-option" id="q90-c" markdown="1">

**C. Several players or staff with the same role**

1. Identify the role and command. Determine when it last worked.
2. Review recent changes in the Changelog and escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Identify the exact node. Check assigned groups, direct permissions, inheritance, contexts and explicit denials in LuckPerms.
- Look for expired temporary grants and plugin-specific restrictions or configuration changes.
- Use LuckPerms verbose logging if the cause remains unclear.

**Handled by** · Moderator → Developer

**References** · [Staff permissions](../plugins/staff-permissions.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md) · [Managing permissions](../learning/developers/mod7.md#managing-and-updating-permissions)

</div>

</details>

<details class="trouble-case" id="q91" markdown="1">
<summary>91 · Command availability</summary>

**What happens when the player attempts to use the command?**

<div class="trouble-option" id="q91-a" markdown="1">

**A. Unknown command**

1. Verify spelling and syntax. Check that the owning plugin documents the command.
2. Confirm installation on the appropriate server or proxy. Escalate unexpected availability issues to a Developer.

</div>

<div class="trouble-option" id="q91-b" markdown="1">

**B. Missing from tab completion but works when typed**

1. Confirm rank and staff role. Check whether the command should be visible to that role.
2. Escalate unexpected missing suggestions to a Developer.

</div>

<div class="trouble-option" id="q91-c" markdown="1">

**C. Incorrect usage or invalid arguments**

1. Review **Common Commands** on the plugin page. Check required arguments and order.
2. Verify exact names including the `.` prefix for Bedrock players. Escalate persistent syntax issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check successful startup, command registration, aliases and potential command conflicts.
- Review TabCompleteFilter configuration, LuckPerms permissions and contexts, and console errors.

**Handled by** · Moderator → Developer

**References** · [Plugin directory](../plugins/index.md) · [TABCompleteFilter](../plugins/server-and-infrastructure/tabcompletefilter.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

### Effective permission check

<details class="trouble-case" id="q92" markdown="1">
<summary>92 · Permission contexts</summary>

**Where does the player’s access differ?**

<div class="trouble-option" id="q92-a" markdown="1">

**A. Different worlds on the same server**

1. Identify the working and failing worlds. Check intended world restrictions and applicable WorldGuard or GriefPrevention protections.
2. Escalate unexpected differences to a Developer.

</div>

<div class="trouble-option" id="q92-b" markdown="1">

**B. Different servers**

1. Identify the working and failing servers. Confirm the responsible plugin is installed on both.
2. Check for intended server-specific access. Escalate unexpected differences to a Developer.

</div>

<div class="trouble-option" id="q92-c" markdown="1">

**C. Testing Server versus live servers**

1. Explain that the Testing Server uses a separate LuckPerms database.
2. Confirm the intended environment and escalate unexpected differences to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify which [LuckPerms](../plugins/proxy/luckperms.md) instance you are reviewing, especially when connecting to Test through Velocity. The proxy editor can point to live permissions.
- Review server and world contexts on group inheritance and nodes. Check direct grants, inherited access and explicit denials.
- Compare effective permissions across environments. Use LuckPerms verbose logging to identify failed checks.

**Handled by** · Moderator → Developer

**References** · [Permission contexts](../learning/developers/mod7.md#rank-contexts) · [Managing permissions](../learning/developers/mod7.md#managing-and-updating-permissions) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q93" markdown="1">
<summary>93 · Unauthorized access</summary>

**What type of unauthorized access has been identified?**

> **Important**<br>
> Unintended access alone does not establish intentional abuse. Use the appropriate moderation procedure if misuse is suspected.

<div class="trouble-option" id="q93-a" markdown="1">

**A. A player can use restricted commands or features**

1. Identify the player, action, server, world and time.
2. Preserve evidence without encouraging further use. Immediately notify a Developer and Server Lead.

</div>

<div class="trouble-option" id="q93-b" markdown="1">

**B. A staff member has permissions exceeding their role**

1. Confirm the role. Review Staff Permissions and the relevant plugin page.
2. Document the unexpected permissions. Notify a Developer and Server Lead.

</div>

<div class="trouble-option" id="q93-c" markdown="1">

**C. An entire group has unintended access**

1. Identify the group and permissions. Determine potential impact.
2. Immediately notify a Developer and Server Lead.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review direct and inherited permissions, wildcards, bypass nodes and temporary assignments.
- Verify inheritance, contexts and permission values. Review recent permission or plugin changes.
- Address active exploits or unintended access under the Permission Management procedure. Verify and document the correction.

**Handled by** · Developer / Server Lead

**References** · [Staff permissions](../plugins/staff-permissions.md) · [Staff responsibilities](../documentation/staff-roles-responsibilities.md) · [Staff abuse](../documentation/standard-procedures.md#322-staff-member-abuses-power) · [Cheating, hacking or exploiting](../documentation/standard-procedures.md#326-cheating-hacking-or-exploiting)

</div>

</details>

<details class="trouble-case" id="q94" markdown="1">
<summary>94 · Permission lookup</summary>

**What permission information are you trying to find?**

<div class="trouble-option" id="q94-a" markdown="1">

**A. Which permissions are assigned to a staff role?**

1. Open **Plugins → Staff Permissions**. Select the staff role and locate the relevant plugin.
2. Review direct assignments and consider access inherited from other roles.

</div>

<div class="trouble-option" id="q94-b" markdown="1">

**B. Which permission does a command require?**

1. Identify the owning plugin. Open its Staff Wiki page and expand **Common Commands**.
2. If the permission is missing, check the plugin’s official documentation.

</div>

<div class="trouble-option" id="q94-c" markdown="1">

**C. Which permissions does a particular player have?**

1. Confirm the username, progression rank, staff role if applicable, server and world.
2. Ask a Developer to verify effective permissions in LuckPerms.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Open the appropriate LuckPerms editor. Review assigned groups, direct permissions and inheritance.
- Check contexts, values and expiration dates. Use verbose logging as needed.

**Wiki Sync**

- The wiki’s permission references come from startup snapshots and may omit recent changes or inherited permissions. Verify discrepancies in LuckPerms.

**Handled by** · All staff → Developer if unresolved

**References** · [Staff permissions](../plugins/staff-permissions.md) · [Plugin directory](../plugins/index.md) · [Managing permissions](../learning/developers/mod7.md#managing-and-updating-permissions)

</div>

</details>

## When to escalate

If the issue persists, use the [handoff checklist](index.md#handoff-checklist) and contact the role listed in the answer. Report active data loss, exploits or severe instability to a Developer and Server Lead immediately.
