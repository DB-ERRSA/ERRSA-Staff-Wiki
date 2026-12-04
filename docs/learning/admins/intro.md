---
tags:
  - ADMIN
  - DEV
  - SERVER LEAD
---

# Admins

Welcome to the Admin learning section. Admins are the next point of contact when an issue requires deeper investigation, judgment, or access than a Moderator has available.

As an Admin, your job is not to take over every report. It is to help Moderators resolve difficult situations, investigate what actually happened, and make careful corrections when the evidence supports them.

!!! warning "Complete the earlier sections first"
    This section builds on [Server Fundamentals](../fundamentals/intro.md){ data-preview } and [Moderator training](../moderators/intro.md){ data-preview }. You should already be comfortable with the server rules, standard procedures, player communication, and staff records.

---

## What Admins Do

Admins are senior moderators with tools for cases that cannot be resolved through ordinary moderation.

Typical responsibilities include:

- Investigating griefing, theft, cheating, and other escalated reports.
- Reviewing player history and evidence before deciding on an action.
- Restoring verified damage or lost property when appropriate.
- Helping players with claim, inventory, and world-related problems.
- Supporting day-to-day operations within their assigned access.
- Recognizing technical problems and handing them off to Developers.

The goal is to resolve an issue fairly while making as few unnecessary changes as possible.

---

## Using Your Admin Tools

Admins inherit Moderator tools and gain access to deeper investigations, item recovery, claim administration, and server diagnostics. You do not need to memorize the entire permission list; learn the few tools that help you solve common problems correctly.

| When you need to… | Start with… |
| --- | --- |
| Find out who changed a block or chest | **CoreProtect**: investigate before rolling anything back. |
| Check a suspicious inventory | **InvSee++**: inspect first; edits are for verified corrections. |
| Review a cheating alert | **Themis**: examine the player's alerts alongside other evidence. |
| Fix a claim-related problem | **GriefPrevention**: confirm ownership and trust before making changes. |
| Diagnose lag or an outage | **spark** and available server logs: gather findings for the technical team. |

You will learn the relevant commands in the modules where they are actually used. The [Plugins](../../plugins/index.md){ data-preview } section contains fuller command references.

!!! danger "Access is not authorization"
    Just because you have access to a command does not mean you can use it without a legitimate reason. A working command is not automatically an approved action. Creating items, moving players with `/sudo`, editing inventories, changing server state, or bypassing protection must have a legitimate staff purpose. Some available commands can cause serious damage when used outside the correct procedure.

### Recommended Client-Side Mods

Although not required, the following client-side mods can make investigations, evidence collection, and item inspections easier for Admins using Minecraft Java Edition.

| Mod | Administrative Benefit |
| --- | --- |
| [ReplayMod](https://modrinth.com/mod/replaymod) | Records gameplay for later review, allowing staff to revisit incidents and collect evidence from different perspectives. |
| [NBT Tooltip](https://modrinth.com/mod/nbttooltip) | Displays additional item data when advanced tooltips (`F3 + H`) are enabled, useful for investigating custom or suspicious items. |
| [ShulkerBoxTooltip](https://modrinth.com/mod/shulkerboxtooltip) | Allows staff to preview the contents of shulker boxes without placing or opening them. |

These mods supplement existing administrative tools but do not replace server-side records or established investigation procedures. Ensure that installed mods are compatible with your Minecraft version and comply with server rules.

---

## Escalating to the Right Role

Moderators usually handle the first player report; Admins investigate escalated cases and perform authorized corrections. Developers handle plugins, configuration, databases, and server faults. The Server Lead handles staff abuse and final administrative decisions. See [Staff Roles & Responsibilities](../../documentation/staff-roles-responsibilities.md){ data-preview } for the complete responsibilities.

---

## When to Handle an Issue Yourself

Before acting, ask yourself:

1. Is this within my role and assigned permissions?
2. Do I have enough reliable information to make a decision?
3. Could this action affect other players, protected areas, or server stability?
4. Is there a procedure I need to follow or approval I need to obtain?

If the answer is unclear, gather the missing information or involve the appropriate staff member. You can still help with evidence and player communication after escalating.

!!! tip "You do not have to fix everything"
    A good escalation explains what happened, what has already been checked, and what still needs attention. That is more useful than trying an uncertain fix on the live server.

---

## Admin Learning Section

By completing the seven modules, you should know:

- How to handle serious incidents and Moderator escalations.
- How to investigate player activity using several sources of evidence.
- When and how to restore damaged builds or missing items.
- How to check basic server health and pass useful findings to Developers.
- How to resolve common claim, plot, and world-access issues.
- How to coordinate the response to larger incidents.

The [Documentation](../../documentation/index.md){ data-preview } section remains the authority for rules and procedures. These modules teach you how to apply them.

Each module ends with a short knowledge check. After Module 7, continue to the [Admin Assessment](../assessments/admin.md){ data-preview }. The [Assessment Process](../assessments/process.md){ data-preview } explains supervised practice, the reviewer, and Server Lead approval. Completing training does not automatically grant a promotion or permission to perform independent restorations.

!!! warning "Practice before changing live player data"
    Do not use player accounts or property to test commands. Before attempting independent rollback, inventory recovery, or similar high-impact actions, complete supervised practice and obtain any separate authorization the [Assessment Process](../assessments/process.md){ data-preview } requires. The CoreProtect screenshots in these modules show actual ERRSA tests; diagrams elsewhere may be illustrative.

---

<nav class="handbook-next" aria-label="Continue reading">
  <a href="../mod1/">
    <span class="handbook-next__copy"><small>Next section</small><strong>Module 1 · Advanced Moderation</strong><span>Learn how to handle difficult cases, repeat offenses, and escalated decisions.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>
</nav>
