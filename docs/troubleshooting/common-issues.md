---
tags:
  - MOD
  - ADMIN
  - DEV
  - SERVER LEAD
---

# Connection & common issues

For registered players, [choose a connection or gameplay issue](#q13). For a new player who has reached the rules or email prompt, [check registration](player-registration.md#q2){ #registration }.

[← All troubleshooting guides](index.md){ .md-button .trouble-guide-back } &nbsp; [Quick reference ↓](#connection-checks)

<div id="guide" class="trouble-wizard" data-start="q1" hidden aria-label="Connection &amp; common issues">
  <div class="trouble-wizard__top"><span class="trouble-wizard__eyebrow">Connection &amp; common issues</span><span class="trouble-wizard__progress"></span></div>
  <div class="trouble-wizard__content" aria-live="polite"></div>
  <div class="trouble-wizard__footer"><button type="button" class="trouble-wizard__back">← Previous question</button><button class="trouble-wizard__restart" type="button"><img class="trouble-refresh-icon" src="../../assets/images/refresh.svg" alt="" width="18" height="18">Start over</button></div>
</div>

## Connection checks

Open a topic to see every answer and its staff references.

<div class="trouble-find" hidden><input type="search" aria-label="Search this guide" placeholder="Search this guide"><span aria-live="polite"></span></div>

<details class="trouble-case" id="q1" markdown="1">
<summary>1 · Registration status</summary>

**Has the player previously completed registration on ERRSA Minecraft?**

If the player cannot reach ERRSA at all, start with the connection check even if they are new.

[A. Yes, they have played on this account before](#q13){ .route }

[B. No, they are new or still verifying](player-registration.md#q2){ .route }

[C. Cannot connect to the server at all](#q14){ .route }

[D. Changed Minecraft accounts or editions](player-registration.md#q11){ .route }

[E. Unsure](player-registration.md#q12){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Player onboarding video](https://www.youtube.com/watch?v=nrxG9c11pdo)

</div>

</details>

### Common player issues

<details class="trouble-case" id="q13" markdown="1">
<summary>13 · Connection and common issues</summary>

**What issue is the player experiencing?**

[A. Cannot connect to the server](#q14){ .route }

[B. Frequently disconnecting or getting kicked](#q25){ .route }

[C. Cannot access another server or world](#q42){ .route }

[D. Lag or performance issues](#q48){ .route }

[E. Cannot build or interact with blocks](#q53){ .route }

[F. Missing items or incorrect inventory](#q57){ .route }

[G. Teleportation, homes or warps](#q61){ .route }

[H. Missing ranks, playtime or rewards](#q65){ .route }

[I. Economy or chest shops](#q70){ .route }

[J. Guilds or quests](#q75){ .route }

[K. Chat or proximity voice chat](#q81){ .route }

[L. PvP issues](#q87){ .route }

[M. Cannot use a command or feature](permissions.md#q89){ .route }

[N. Other issues](#q88){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Player support](../learning/fundamentals/mod3.md) · [Player Handbook](https://errsa-minecraft-handbook.onrender.com/handbook.html)

</div>

</details>

<details class="trouble-case" id="q14" markdown="1">
<summary>14 · Connection troubleshooting</summary>

**Which edition of Minecraft is the player attempting to connect with?**

[A. Java Edition](#q15){ .route }

[B. Bedrock Edition](#q34){ .route }

<div class="trouble-option" id="q14-c" markdown="1">

**C. Unsure**

1. Ask which device the player is using. On Windows, ask whether they launched **Java Edition** or **Minecraft for Windows**.
2. Mac and Linux players typically use Java Edition. Xbox, PlayStation, Nintendo Switch, iPhone, iPad and Android players use Bedrock Edition.

[→ Continue with Java](#q15){ .further }

[→ Continue with Bedrock](#q34){ .further }

</div>

[D. Multiple players cannot connect](#q32){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility)

</div>

</details>

### Java connections

<details class="trouble-case" id="q15" markdown="1">
<summary>15 · Java connection errors</summary>

**What error does the player receive when attempting to connect?**

Confirm the Java address <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>. Ask for the game version and exact error or a redacted screenshot.

[A. Outdated client, outdated server or incompatible version](#q16){ .route }

[B. Connection timed out](#q17){ .route }

[C. Connection refused](#q20){ .route }

[D. Unknown host or cannot resolve hostname](#q21){ .route }

[E. Failed to verify username or invalid session](#q22){ .route }

[F. Server is under maintenance](#q23){ .route }

[G. Banned from the server](#q24){ .route }

[H. Disconnected or kicked during login](#q25){ .route }

[I. Other or unknown error](#q33){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility)

</div>

</details>

<details class="trouble-case" id="q16" markdown="1">
<summary>16 · Java version compatibility</summary>

**What Minecraft Java Edition version is the player using?**

<div class="trouble-option" id="q16-a" markdown="1">

**A. Older than the server’s Minecraft version**

1. Explain that ERRSA does not support older Java clients.
2. Have the player select a supported version in the Minecraft Launcher, launch it and reconnect.

</div>

<div class="trouble-option" id="q16-b" markdown="1">

**B. The same version as the server**

1. Confirm the Java address <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>.
2. Try an unmodified Minecraft installation.
3. If unsuccessful, collect the exact error and escalate to a Developer.

</div>

<div class="trouble-option" id="q16-c" markdown="1">

**C. Newer than the server’s Minecraft version**

1. Check `#staff-logs` for [ViaVersion](../plugins/proxy/viaversion.md) compatibility notifications.
2. Have the player temporarily switch to the server’s native Minecraft version.
3. Report the result to a Developer. If the native version works, flag a possible compatibility issue.

</div>

<div class="trouble-option" id="q16-d" markdown="1">

**D. The player is unsure**

1. Check the selected installation in the launcher or the version displayed on Minecraft’s main menu.
2. Compare the game version with the running server release and choose the matching option.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify which [ViaVersion](../plugins/proxy/viaversion.md) build is running on Velocity and whether it supports the player’s Minecraft version.
- Check whether the automatic updater downloaded the latest compatible release. Confirm that it actually loaded.
- Review Velocity console logs for compatibility errors. Coordinate required updates or restarts with the Server Lead.

**Handled by** · Moderator → Developer if unresolved

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

<details class="trouble-case" id="q17" markdown="1">
<summary>17 · Java connection timeout</summary>

**Are other players able to connect to ERRSA Minecraft?**

<div class="trouble-option" id="q17-a" markdown="1">

**A. Yes, only this player is affected**

1. Confirm the address <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>. Restart Minecraft and reconnect.
2. Ask whether other Minecraft servers work. If unsure, try another trusted server.

[→ Other servers work](#q18){ .further }

[→ Other servers also fail](#q19){ .further }

</div>

[B. Multiple players cannot connect](#q32){ .route }

<div class="trouble-option" id="q17-c" markdown="1">

**C. Unsure whether others are affected**

1. Test the connection yourself. Check Discord staff channels for reports or scheduled maintenance.
2. Ask another staff member to test if needed. Use the matching option above.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Server operations](../learning/admins/mod5.md)

</div>

</details>

<details class="trouble-case" id="q18" markdown="1">
<summary>18 · ERRSA-specific Java connection issues</summary>

**At what point does the connection time out?**

<div class="trouble-option" id="q18-a" markdown="1">

**A. Before reaching the server**

1. Confirm <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span> and try **Direct Connection**.
2. Ask whether they are using a VPN or proxy.
3. If unresolved, collect the error and escalate to a Developer.

</div>

<div class="trouble-option" id="q18-b" markdown="1">

**B. During login or terrain loading**

1. Ask whether the player connected successfully before.
2. Try an unmodified Minecraft installation.
3. Ask an Admin with access to monitor the live console during an attempt. Escalate persistent issues to a Developer.

</div>

[C. After successfully joining](#q25){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Velocity logs for incoming attempts. Determine whether the connection reaches the destination Paper server.
- Review authentication, forwarding and timeout errors, including any plugin errors during player initialization.
- Check for network or hosting issues through Apex Hosting.

**Handled by** · Moderator → Admin → Developer

**References** · [Server operations](../learning/admins/mod5.md) · [Server architecture](../learning/developers/mod1.md)

</div>

</details>

<details class="trouble-case" id="q19" markdown="1">
<summary>19 · Client and network issues</summary>

**Can the player access the internet outside Minecraft?**

<div class="trouble-option" id="q19-a" markdown="1">

**A. Yes, but they cannot connect to any Minecraft servers**

1. Restart Minecraft and the launcher where applicable. Confirm they are signed into Microsoft.
2. Try an unmodified installation on Java Edition.
3. Check whether a VPN, firewall or antivirus is interfering with Minecraft. Keep security protections enabled.
4. Restart the device and try again. Refer persistent issues to Minecraft Support or ERAU IT for the campus network.

</div>

<div class="trouble-option" id="q19-b" markdown="1">

**B. No, general internet access also fails**

1. Confirm the device is online. Disconnect and reconnect to the network.
2. Restart the device. If unresolved, contact ERAU IT or the internet service provider.

</div>

<div class="trouble-option" id="q19-c" markdown="1">

**C. Another network such as a mobile hotspot works**

1. Explain that the issue likely involves the original network.
2. Recommend contacting ERAU IT or the internet service provider.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → External support if unresolved

**References** · [Minecraft Help](https://help.minecraft.net/) · [Player support](../learning/fundamentals/mod3.md)

</div>

</details>

<details class="trouble-case" id="q20" markdown="1">
<summary>20 · Connection refused</summary>

**Are other players receiving the same connection error?**

[A. Yes, multiple players are affected](#q32){ .route }

<div class="trouble-option" id="q20-b" markdown="1">

**B. No, only this player is affected**

1. Confirm <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>. Remove and re-add the saved server, then try **Direct Connection**.
2. Restart Minecraft and try again. Check other Minecraft servers.
3. Escalate an unresolved ERRSA-only failure to a Developer.

[→ If other servers also fail, check the client and network](#q19){ .further }

</div>

<div class="trouble-option" id="q20-c" markdown="1">

**C. Unsure whether others are affected**

1. Try connecting yourself. Check Discord staff channels for outages or maintenance. Use the matching option above.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify the Velocity proxy is online in Apex Hosting. Confirm its address and port configuration.
- Review Velocity startup and connection logs. Determine whether the attempt reaches the proxy and check for hosting or network issues.

**Handled by** · Moderator → Developer if unresolved

**References** · [Server architecture](../learning/developers/mod1.md) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

<details class="trouble-case" id="q21" markdown="1">
<summary>21 · Unknown host</summary>

**Is the player using the correct server address?**

<div class="trouble-option" id="q21-a" markdown="1">

**A. No, the address is incorrect**

1. Give the player <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>. Update the saved server address and reconnect.

</div>

<div class="trouble-option" id="q21-b" markdown="1">

**B. Yes, the address is correct**

1. Check for extra spaces or characters. Try **Direct Connection**.
2. Ask whether other servers work and whether other players see the same error.
3. If unresolved, escalate to a Developer.

</div>

[C. Multiple players receive the same error](#q32){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check the configured Apex subdomain. Confirm <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span> resolves to the correct destination.
- Review recent IP, port or subdomain changes. Check for DNS or hosting issues and contact Apex support if necessary.

**Handled by** · Moderator → Developer if unresolved

**References** · [Server architecture](../learning/developers/mod1.md) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

<details class="trouble-case" id="q22" markdown="1">
<summary>22 · Minecraft authentication</summary>

**What authentication error is the player receiving?**

<div class="trouble-option" id="q22-a" markdown="1">

**A. Invalid session**

1. Fully close Minecraft and its launcher.
2. Reopen the launcher, sign out and sign back into the Microsoft account.
3. Relaunch Minecraft and reconnect.

</div>

<div class="trouble-option" id="q22-b" markdown="1">

**B. Failed to verify username**

1. Confirm the player is using an authenticated Minecraft account.
2. Restart Minecraft and sign back into the launcher.
3. Check whether other Minecraft servers work. Escalate an ERRSA-only failure to a Developer.

</div>

<div class="trouble-option" id="q22-c" markdown="1">

**C. Authentication servers are unavailable**

1. Check official Minecraft and Xbox service notices. Ask whether other players are affected.
2. For a confirmed outage, advise the player to wait until service is restored.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Velocity authentication errors and confirm the proxy is authenticating players correctly.
- Check Microsoft and Minecraft service disruptions and recent proxy authentication or player forwarding changes.
- Keep online-mode authentication enabled.

**Handled by** · Moderator → Developer or external support if unresolved

**References** · [Xbox status](https://support.xbox.com/en-US/xbox-live-status) · [Minecraft Help](https://help.minecraft.net/)

</div>

</details>

<details class="trouble-case" id="q23" markdown="1">
<summary>23 · Server maintenance</summary>

**Is scheduled maintenance currently taking place?**

<div class="trouble-option" id="q23-a" markdown="1">

**A. Yes, maintenance is scheduled**

1. Check the Discord announcement. Let the player know maintenance is underway.
2. Share a completion estimate only if officially announced. Advise reconnecting once maintenance ends.

</div>

<div class="trouble-option" id="q23-b" markdown="1">

**B. No maintenance has been announced**

1. Check staff channels for maintenance or emergency work. Ask whether others see the same message.
2. Contact a Developer or Server Lead to confirm whether maintenance mode is intentional.

</div>

<div class="trouble-option" id="q23-c" markdown="1">

**C. Maintenance ended but players still cannot connect**

1. Confirm maintenance has officially concluded. Have the player reconnect.
2. Escalate persistent issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify the [Maintenance](../plugins/proxy/maintenance.md) plugin’s status on Velocity and whether staff enabled it intentionally.
- Review console activity and staff communications. Coordinate with the Server Lead before disabling maintenance mode.

**Handled by** · Moderator → Developer / Server Lead

**References** · [Server operations](../learning/admins/mod5.md) · [Discord](../tools/discord/index.md)

</div>

</details>

<details class="trouble-case" id="q24" markdown="1">
<summary>24 · Banned from the server</summary>

**Why is the player requesting assistance with their ban?**

<div class="trouble-option" id="q24-a" markdown="1">

**A. They want to appeal**

1. Direct them to the official Ban Appeal Form in the Discord welcome channel or their disciplinary notification email.
2. Explain the appeal procedure without promising an outcome.

</div>

<div class="trouble-option" id="q24-b" markdown="1">

**B. They believe the ban was a mistake**

1. Confirm their Minecraft username. Review the associated player logs and disciplinary records privately.
2. Escalate suspected administrative errors to a Server Lead. Otherwise, direct them to the official appeal process.

</div>

<div class="trouble-option" id="q24-c" markdown="1">

**C. Their temporary ban expired but they still cannot connect**

1. Verify the original duration and expiration time against the player logs.
2. Ask for a redacted screenshot of the current message. Escalate discrepancies to an Admin or Server Lead.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Admin / Server Lead

**References** · [Ban appeals](../documentation/standard-procedures.md#33-ban-appeals) · [Incident records](../documentation/logging-documentation.md#44-incident-records)

</div>

</details>

### Kicks, disconnections and outages

<details class="trouble-case" id="q25" markdown="1">
<summary>25 · Disconnections and kicks</summary>

**When is the player being disconnected or kicked?**

Request the exact message or a redacted screenshot. Record edition, version, approximate time and whether the issue is reproducible. Use these checks for Java and Bedrock.

[A. Immediately upon connecting](#q26){ .route }

[B. While loading terrain](#q27){ .route }

[C. When switching servers or worlds](#q28){ .route }

[D. When performing a specific action](#q29){ .route }

[E. After an anti-cheat or exploit prevention flag](#q30){ .route }

[F. Randomly during normal gameplay](#q31){ .route }

[G. Multiple players disconnect simultaneously](#q32){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Server operations](../learning/admins/mod5.md)

</div>

</details>

<details class="trouble-case" id="q26" markdown="1">
<summary>26 · Disconnection during login</summary>

**Has the player successfully connected to ERRSA Minecraft before?**

<div class="trouble-option" id="q26-a" markdown="1">

**A. Yes, they have connected previously**

1. Ask when they last connected successfully and whether they updated Minecraft, installed mods or changed devices.
2. Restart Minecraft and reconnect. For Java, try an unmodified installation.
3. Escalate unresolved issues directly to a Developer.

</div>

<div class="trouble-option" id="q26-b" markdown="1">

**B. No, this is their first connection**

1. Check the correct entry for their edition. Java uses <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>. Bedrock uses <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>.
2. Confirm they are running a supported game version. Ask whether they reached registration before disconnecting.
3. If registration never began, escalate to a Developer.

[→ If registration began, check the interrupted registration](player-registration.md#q9){ .further }

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Velocity and Paper logs to identify the failing login stage.
- Check [ViaVersion](../plugins/proxy/viaversion.md) for Java or [Geyser](../plugins/proxy/geyser.md) and [Floodgate](../plugins/proxy/floodgate.md) for Bedrock.
- Investigate authentication, forwarding and plugin errors.

**Handled by** · Moderator → Developer

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility) · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md)

</div>

</details>

<details class="trouble-case" id="q27" markdown="1">
<summary>27 · Disconnection while loading terrain</summary>

**Does the player consistently disconnect while loading the world?**

<div class="trouble-option" id="q27-a" markdown="1">

**A. Yes, every time they join**

1. Ask where they were before it started and whether they teleported, switched worlds or entered a new area.
2. Temporarily lower render distance. Try an unmodified installation on Java.
3. Escalate persistent issues to a Developer.

</div>

<div class="trouble-option" id="q27-b" markdown="1">

**B. Only in a specific location**

1. Obtain the world and approximate coordinates. Ask what they were doing when the problem began.
2. Check for similar reports in that area. Escalate to a Developer.

</div>

[C. It occurs randomly](#q31){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check logs for chunk loading, entity or packet errors. Use spark to examine entity counts and performance.
- Investigate possible chunk corruption or problematic player data. Compare Java with Bedrock.
- Arrange relocation to a safe location if necessary.

**Handled by** · Moderator → Developer

**References** · [Performance checks](../learning/admins/mod5.md#quick-server-checks) · [Reading server logs](../learning/developers/mod5.md#server-logs-other-logs)

</div>

</details>

<details class="trouble-case" id="q28" markdown="1">
<summary>28 · Disconnection during transfers</summary>

**When does the player disconnect during a transfer?**

<div class="trouble-option" id="q28-a" markdown="1">

**A. When switching servers through /servers**

1. Record the original server and destination. Check whether the destination is online and accessible through [EventBridge](../plugins/proxy/eventbridge.md).
2. Ask whether other players can transfer successfully. Record the exact disconnect message.
3. Escalate unresolved issues to a Developer.

</div>

<div class="trouble-option" id="q28-b" markdown="1">

**B. When switching worlds through a portal, warp or command**

1. Identify both worlds and the portal, warp or command used. Check whether others are affected.
2. If the failure is unrelated to loading terrain, escalate to a Developer.

[→ If disconnected while loading terrain, check world loading](#q27){ .further }

</div>

[C. Returned to the original server without disconnecting](#q43-d){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Compare Velocity and Paper logs during the transfer. Verify destination availability and [EventBridge](../plugins/proxy/eventbridge.md) configuration.
- Check Multiverse world status and portal configuration as applicable.
- Investigate player forwarding, teleportation and inventory synchronization errors.
- Check [Geyser](../plugins/proxy/geyser.md) and [Floodgate](../plugins/proxy/floodgate.md) compatibility if only Bedrock is affected.

**Handled by** · Moderator → Developer

**References** · [EventBridge on Velocity](../plugins/proxy/eventbridge.md) · [EventBridge on Paper](../plugins/server-and-infrastructure/eventbridge.md) · [Multiverse-Core](../plugins/worlds-and-building/multiverse-core.md) · [Multiverse-Portals](../plugins/worlds-and-building/multiverse-portals.md)

</div>

</details>

<details class="trouble-case" id="q29" markdown="1">
<summary>29 · Disconnection during a specific action</summary>

**What action causes the player to disconnect?**

<div class="trouble-option" id="q29-a" markdown="1">

**A. Executing a command or using a menu**

1. Record the exact command or menu interaction. Identify its plugin.
2. Ask whether it happens consistently and escalate unresolved cases to a Developer.

</div>

<div class="trouble-option" id="q29-b" markdown="1">

**B. Interacting with an item, block or entity**

1. Identify the object, world and coordinates. Ask about custom properties, enchantments or modifications.
2. Advise the player to avoid repeating the interaction. Escalate to a Developer.

</div>

[C. Triggering an anti-cheat or exploit prevention kick](#q30){ .route }

<div class="trouble-option" id="q29-d" markdown="1">

**D. Another specific action**

1. Record the steps leading to disconnection, message and approximate timestamp. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review the surrounding logs and identify the plugin or mechanic handling the action.
- Check conflicts, configuration, compatibility, packet, entity and item data errors.
- Reproduce on the Testing Server where appropriate. Review plugin documentation and known issues.

**Handled by** · Moderator → Developer

**References** · [Plugin directory](../plugins/index.md) · [Testing Server](../learning/developers/mod5.md#using-the-testing-server) · [Reading server logs](../learning/developers/mod5.md#server-logs-other-logs)

</div>

</details>

<details class="trouble-case" id="q30" markdown="1">
<summary>30 · Anti-cheat and exploit prevention kicks</summary>

**Which security plugin appears to be causing the disconnection?**

> **Important**<br>
> An automated kick or violation alone does not establish cheating. Follow the Cheating, Hacking, or Exploiting procedure if intentional misconduct is suspected.

<div class="trouble-option" id="q30-a" markdown="1">

**A. Themis**

1. Ask what the player did immediately before the kick. Record the exact message and approximate time.
2. Review available alerts and ask about lag or unusual movement. Escalate suspected false positives to a Developer.

</div>

<div class="trouble-option" id="q30-b" markdown="1">

**B. [ExploitFixer](../plugins/permissions-and-moderation/exploitfixer.md)**

1. Record the exact message, time, edition and version. Identify the item, inventory interaction or action involved.
2. Advise the player to avoid repeating the action. Escalate to a Developer.

</div>

<div class="trouble-option" id="q30-c" markdown="1">

**C. Unknown security plugin**

1. Record the exact kick message, time and preceding actions. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review violation logs and console messages. Identify the check that triggered and review its configuration.
- Check for conflicts with [ViaVersion](../plugins/proxy/viaversion.md), [Geyser](../plugins/proxy/geyser.md) or other plugins. Distinguish legitimate detection from a possible false positive.
- Test proposed changes on the Testing Server.

**Handled by** · Moderator → Developer

**References** · [Themis](../plugins/permissions-and-moderation/themis.md) · [Reviewing flags](../learning/moderators/mod4.md) · [Cheating, hacking or exploiting](../documentation/standard-procedures.md#326-cheating-hacking-or-exploiting)

</div>

</details>

<details class="trouble-case" id="q31" markdown="1">
<summary>31 · Intermittent disconnections</summary>

**Does the player experience random disconnections on other Minecraft servers?**

[A. Yes, other servers are affected](#q19){ .route }

<div class="trouble-option" id="q31-b" markdown="1">

**B. No, only ERRSA is affected**

1. Ask how often it occurs and whether lag or rubber-banding precedes it.
2. Collect exact messages and timestamps. Check whether multiple ERRSA servers or worlds are involved.
3. Escalate persistent issues to a Developer.

</div>

[C. Multiple players are disconnecting](#q32){ .route }

<div class="trouble-option" id="q31-d" markdown="1">

**D. The player is unsure**

1. Try another trusted server. Record future messages and timestamps, then choose the matching option.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Compare Velocity and Paper logs with the reported times. Review spark performance data.
- Check network interruptions, timeouts, resource limitations, scheduled tasks and backups.
- Look for patterns across versions, editions or locations. Contact Apex Hosting for suspected hosting issues.

**Handled by** · Moderator → Developer if unresolved

**References** · [Server operations](../learning/admins/mod5.md) · [Performance checks](../learning/admins/mod5.md#quick-server-checks) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

<details class="trouble-case" id="q32" markdown="1">
<summary>32 · Server outages</summary>

**Which parts of the ERRSA Minecraft network are affected?**

<div class="trouble-option" id="q32-a" markdown="1">

**A. All players are unable to connect**

1. Check Discord for maintenance or known outages. Test the connection yourself and check both editions.
2. Immediately notify a Developer or Server Lead.

</div>

<div class="trouble-option" id="q32-b" markdown="1">

**B. Only Java players are affected**

1. Record affected versions. Check `#staff-logs` for [ViaVersion](../plugins/proxy/viaversion.md) notifications. Escalate to a Developer.

</div>

<div class="trouble-option" id="q32-c" markdown="1">

**C. Only Bedrock players are affected**

1. Confirm <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>. Ask whether Bedrock recently updated.
2. Check `#staff-logs` for [Geyser](../plugins/proxy/geyser.md) or [Floodgate](../plugins/proxy/floodgate.md) notifications. Escalate to a Developer.

</div>

<div class="trouble-option" id="q32-d" markdown="1">

**D. Only a specific server is inaccessible**

1. Identify the affected server and confirm whether others remain accessible.
2. Check whether [EventBridge](../plugins/proxy/eventbridge.md) intentionally restricts access. Escalate unexpected outages to a Developer or Server Lead.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify all affected servers in Apex Hosting. Review Velocity and Paper logs, crash reports, startup failures and resource limits.
- Verify plugin versions and compatibility. Check connectivity between the proxy and affected servers.
- Follow the Server Crashes procedure when applicable. Contact Apex Hosting support if necessary.

**Handled by** · Moderator → Developer / Server Lead

**References** · [Server crashes](../documentation/standard-procedures.md#321-server-crashes) · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

<details class="trouble-case" id="q33" markdown="1">
<summary>33 · General connection issues</summary>

**Is the player receiving an error that the other connection checks did not cover?**

<div class="trouble-notes" markdown="1">

**Moderator Troubleshooting**

- Collect the exact error or a redacted screenshot, edition and version.
- Verify the entry for the player’s edition. Java uses <span data-entry="java">[Java address](../learning/developers/mod1.md#velocity-the-networks-entry-point)</span>. Bedrock uses <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>.
- Ask whether they previously connected and whether other servers work.
- Record the most recent attempt time. Escalate unresolved issues to a Developer.

**Developer Troubleshooting**

- Review Velocity and Paper logs at the reported timestamp. Determine where the attempt fails.
- Investigate relevant plugins and dependencies. Review recent server changes and updates.
- Check official documentation and known issues. Contact Apex Hosting support if necessary.

**Handled by** · Moderator → Developer

**References** · [Server architecture](../learning/developers/mod1.md) · [Reading server logs](../learning/developers/mod5.md#server-logs-other-logs) · [Plugin directory](../plugins/index.md)

</div>

</details>

### Bedrock connections

<details class="trouble-case" id="q34" markdown="1">
<summary>34 · Bedrock connection errors</summary>

**What error does the player receive when attempting to connect?**

Confirm <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>. Record the device, game version and exact error or a redacted screenshot.

[A. Outdated client, outdated server or incompatible version](#q35){ .route }

[B. Unable to connect to world](#q36){ .route }

[C. Connection timed out](#q37){ .route }

[D. Incorrect server address or port](#q38){ .route }

[E. Microsoft account authentication error](#q39){ .route }

[F. Multiplayer is disabled or restricted](#q40){ .route }

[G. Unable to add an external server](#q41){ .route }

[H. Server is under maintenance](#q23){ .route }

[I. Banned from the server](#q24){ .route }

[J. Disconnected or kicked](#q25){ .route }

[K. Other or unknown error](#q33){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility) · [Floodgate](../plugins/proxy/floodgate.md)

</div>

</details>

<details class="trouble-case" id="q35" markdown="1">
<summary>35 · Bedrock version compatibility</summary>

**What Minecraft Bedrock version is the player using?**

<div class="trouble-option" id="q35-a" markdown="1">

**A. Older than the supported versions**

1. Check the device’s official app store or launcher for available updates.
2. Install the appropriate update, restart Minecraft and reconnect.

</div>

<div class="trouble-option" id="q35-b" markdown="1">

**B. A supported version**

1. Confirm <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>. Restart Minecraft and reconnect.
2. Collect the exact error and escalate to a Developer if unsuccessful.

</div>

<div class="trouble-option" id="q35-c" markdown="1">

**C. Newer than the supported versions**

1. Check `#staff-logs` for [Geyser](../plugins/proxy/geyser.md) notifications. Ask whether other Bedrock players are affected.
2. Explain that a recent Bedrock update may require a corresponding [Geyser](../plugins/proxy/geyser.md) update. Escalate to a Developer.

</div>

<div class="trouble-option" id="q35-d" markdown="1">

**D. The player is unsure**

1. Open Minecraft and locate the version on the main menu.
2. Compare it with the running [Geyser](../plugins/proxy/geyser.md) build’s supported versions. Ask a Developer if uncertain.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check the running [Geyser](../plugins/proxy/geyser.md) and [Floodgate](../plugins/proxy/floodgate.md) versions. Confirm that the Geyser build supports the affected Bedrock client.
- Check whether the automatic updater downloaded compatible releases. Verify that the updates loaded.
- Review Velocity compatibility errors and coordinate required updates or restarts with the Server Lead.

**Handled by** · Moderator → Developer if unresolved

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility) · [Floodgate](../plugins/proxy/floodgate.md) · [Apex Hosting](../tools/apex-hosting/index.md)

</div>

</details>

<details class="trouble-case" id="q36" markdown="1">
<summary>36 · Unable to connect to world</summary>

**Are other Bedrock players able to connect?**

<div class="trouble-option" id="q36-a" markdown="1">

**A. Yes, only this player is affected**

1. Confirm <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>. Remove and re-add the saved entry if the device supports it.
2. Confirm Microsoft sign-in. Restart Minecraft and reconnect.
3. Try another trusted Bedrock server. Escalate to a Developer if other servers work.

[→ Other servers also fail](#q19){ .further }

[→ Multiplayer is unavailable](#q40){ .further }

</div>

[B. No, multiple Bedrock players are affected](#q32-c){ .route }

<div class="trouble-option" id="q36-c" markdown="1">

**C. Unsure whether other Bedrock players are affected**

1. Ask another Bedrock player or staff member to test. Check Discord for similar reports and choose the matching option.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review [Geyser](../plugins/proxy/geyser.md) and [Floodgate](../plugins/proxy/floodgate.md) messages and determine whether the attempt reaches Velocity.
- Verify Bedrock configuration and NetherNet connectivity. Check recent game and plugin updates.
- Investigate authentication or connection errors.

**Handled by** · Moderator → Developer

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility) · [Floodgate](../plugins/proxy/floodgate.md)

</div>

</details>

<details class="trouble-case" id="q37" markdown="1">
<summary>37 · Bedrock connection timeout</summary>

**When does the connection time out?**

[A. Before reaching the server](#q36){ .route }

[B. During login](#q26){ .route }

[C. While loading terrain](#q27){ .route }

[D. After joining successfully](#q25){ .route }

[E. Multiple Bedrock players are experiencing timeouts](#q32-c){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Version compatibility](../learning/developers/mod1.md#minecraft-versions-player-compatibility)

</div>

</details>

<details class="trouble-case" id="q38" markdown="1">
<summary>38 · Bedrock address and port</summary>

**Is the player using the correct Bedrock connection information?**

Use <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>.

<div class="trouble-option" id="q38-a" markdown="1">

**A. No, the entry is incorrect**

1. Provide <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>.
2. Update the saved connection information. Check for extra spaces or characters, then reconnect.

</div>

[B. Yes, the entry is correct](#q36){ .route }

[C. They cannot find an option to add a server](#q41){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Bedrock connection update](../changelog/releases.md)

</div>

</details>

<details class="trouble-case" id="q39" markdown="1">
<summary>39 · Microsoft authentication</summary>

**What Microsoft account issue is the player experiencing?**

<div class="trouble-option" id="q39-a" markdown="1">

**A. They are not signed in**

1. Sign in through Minecraft. Confirm the Xbox gamertag appears on the main menu and reconnect.

</div>

<div class="trouble-option" id="q39-b" markdown="1">

**B. They are signed in but receive an authentication error**

1. Restart Minecraft. Sign out of Microsoft and sign back in.
2. Check another Bedrock server. Escalate to a Developer if only ERRSA fails.

</div>

<div class="trouble-option" id="q39-c" markdown="1">

**C. They cannot sign in**

1. Check Xbox service status. Have the player verify their own login on Microsoft’s official site. Never request credentials.
2. Refer unresolved account issues to Microsoft Support.

</div>

[D. They are signed in but cannot access multiplayer](#q40){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review [Geyser](../plugins/proxy/geyser.md) and [Floodgate](../plugins/proxy/floodgate.md) authentication logs. Check [Floodgate on Velocity](../plugins/proxy/floodgate.md) and [Floodgate on Primary](../plugins/server-and-infrastructure/floodgate.md).
- Check authentication and forwarding errors, then Microsoft and Xbox service disruptions.

**Handled by** · Moderator → Developer or Microsoft Support

**References** · [Xbox status](https://support.xbox.com/en-US/xbox-live-status) · [Microsoft Support](https://support.microsoft.com/) · [Floodgate](../plugins/proxy/floodgate.md)

</div>

</details>

<details class="trouble-case" id="q40" markdown="1">
<summary>40 · Multiplayer and platform restrictions</summary>

**What multiplayer restriction is the player experiencing?**

<div class="trouble-option" id="q40-a" markdown="1">

**A. Multiplayer is disabled by Microsoft account settings**

1. Ask the player to review Xbox privacy and online safety settings for multiplayer and cross-network play.
2. After any authorized changes, restart Minecraft and reconnect.

</div>

<div class="trouble-option" id="q40-b" markdown="1">

**B. Parental controls restrict multiplayer**

1. Explain that Microsoft family settings or device controls may restrict multiplayer.
2. Have the player ask their family organizer to review the settings.

</div>

<div class="trouble-option" id="q40-c" markdown="1">

**C. Online multiplayer is unavailable on a console**

1. Check internet access and any required online multiplayer subscription.
2. Confirm whether other multiplayer servers work. Refer unresolved restrictions to console support.

</div>

[D. Multiplayer works but the player cannot add a custom server](#q41){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → External support if unresolved

**References** · [Xbox status](https://support.xbox.com/en-US/xbox-live-status) · [Microsoft Support](https://support.microsoft.com/)

</div>

</details>

<details class="trouble-case" id="q41" markdown="1">
<summary>41 · Console connections</summary>

**Which device is the player attempting to connect from?**

<div class="trouble-option" id="q41-a" markdown="1">

**A. Xbox, PlayStation or Nintendo Switch**

1. Explain that these console editions do not natively support adding custom external servers.
2. Connecting to ERRSA may require an alternative method.
3. Recommend Minecraft Bedrock on Windows or a mobile device if available.

</div>

<div class="trouble-option" id="q41-b" markdown="1">

**B. Windows PC, iPhone, iPad or Android**

1. Open **Play → Servers → Add Server**.
2. Use **ERRSA Minecraft** for the server name and enter <span data-entry="bedrock">[Bedrock address and port](../changelog/releases.md)</span>.
3. Select **Add and Play**.

[→ If unsuccessful, check Bedrock connectivity](#q36){ .further }

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Bedrock connection update](../changelog/releases.md)

</div>

</details>

### Server and world access

<details class="trouble-case" id="q42" markdown="1">
<summary>42 · Server and world access</summary>

**What is the player attempting to access?**

Record their current server and world, destination, command, portal or menu and any error or access denial.

[A. Another server through /servers](#q43){ .route }

[B. A specific world through a portal or warp](#q44){ .route }

[C. The Creative world or their plot](#q45){ .route }

[D. An event or minigame](#q46){ .route }

[E. A staff-restricted server or world](#q47){ .route }

[F. Disconnected while attempting to transfer](#q28){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [EventBridge](../plugins/server-and-infrastructure/eventbridge.md) · [Worlds and protections](../learning/admins/mod6.md)

</div>

</details>

<details class="trouble-case" id="q43" markdown="1">
<summary>43 · Server access</summary>

**What happens when the player tries to join another server through /servers?**

<div class="trouble-option" id="q43-a" markdown="1">

**A. The destination is missing**

1. Identify the server. Confirm whether it should be publicly visible and whether [EventBridge](../plugins/proxy/eventbridge.md) hides or restricts it intentionally.
2. Escalate an unexpected omission to a Developer.

</div>

<div class="trouble-option" id="q43-b" markdown="1">

**B. The destination is offline or unavailable**

1. Check Discord for maintenance or outages. Confirm whether others can access the destination.

[→ If unexpectedly unavailable, check the affected server](#q32-d){ .further }

</div>

<div class="trouble-option" id="q43-c" markdown="1">

**C. Access denied**

1. Confirm whether the server allows public access. Check current event and staff restrictions.
2. Escalate to a Developer if the player should have access.

</div>

<div class="trouble-option" id="q43-d" markdown="1">

**D. Returned to the original server**

1. Collect the exact error, attempted transfer time and whether other players have the same issue.
2. Escalate to a Developer.

</div>

[E. The /servers command does not work](permissions.md#q89){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check destination status in Apex Hosting and visibility and access in [EventBridge](../plugins/proxy/eventbridge.md).
- Verify Velocity’s server configuration. Review Velocity and destination server logs.
- Check applicable [LuckPerms](../plugins/proxy/luckperms.md) permissions and contexts.

**Handled by** · Moderator → Developer

**References** · [EventBridge on Velocity](../plugins/proxy/eventbridge.md) · [EventBridge on Paper](../plugins/server-and-infrastructure/eventbridge.md) · [Apex Hosting](../tools/apex-hosting/index.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q44" markdown="1">
<summary>44 · World access</summary>

**What happens when the player attempts to enter another world?**

<div class="trouble-option" id="q44-a" markdown="1">

**A. The portal does not respond**

1. Identify the portal and confirm they are entering the correct one. Ask whether other players can use it.
2. Escalate an unexpectedly unresponsive portal to a Developer.

</div>

<div class="trouble-option" id="q44-b" markdown="1">

**B. Access denied**

1. Check whether the world is public and whether EventBridge intentionally restricts it.
2. Escalate to a Developer if the player should have access.

</div>

<div class="trouble-option" id="q44-c" markdown="1">

**C. Teleported to the wrong location**

1. Record original and destination worlds and coordinates, plus the portal, warp or command used.
2. Check whether others are affected and escalate to a Developer.

</div>

[D. Disconnected during teleportation](#q28){ .route }

[E. Teleportation command does not work](#q61){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify the destination world is loaded in Multiverse-Core. Review Multiverse-Portals configuration if applicable.
- Check EventBridge world access, WorldGuard region flags and teleportation triggers.
- Verify LuckPerms permissions and world contexts. Check console logs for teleportation errors.

**Handled by** · Moderator → Developer

**References** · [Multiverse-Core](../plugins/worlds-and-building/multiverse-core.md) · [Multiverse-Portals](../plugins/worlds-and-building/multiverse-portals.md) · [EventBridge](../plugins/server-and-infrastructure/eventbridge.md) · [WorldGuard](../plugins/worlds-and-building/worldguard.md)

</div>

</details>

<details class="trouble-case" id="q45" markdown="1">
<summary>45 · Creative and PlotSquared</summary>

**What issue is the player experiencing in the Creative world?**

[A. Cannot access Creative](#q44){ .route }

<div class="trouble-option" id="q45-b" markdown="1">

**B. Unsure how to claim a plot**

1. Confirm they are in Creative. Use `/plot auto` to claim an available plot.
2. Explain that `/plot home` returns them to their plot.

</div>

<div class="trouble-option" id="q45-c" markdown="1">

**C. Cannot build on their own plot**

1. Stand on the plot and run `/plot info`. Confirm ownership and check the affected block is within the plot boundaries.
2. Escalate persistent restrictions to an Admin.

</div>

<div class="trouble-option" id="q45-d" markdown="1">

**D. Cannot build on another player’s plot**

1. Use `/plot info` to confirm ownership and membership.
2. Explain that the owner must grant building access.

</div>

<div class="trouble-option" id="q45-e" markdown="1">

**E. Cannot use WorldEdit**

1. Confirm the player is within their authorized plot boundaries. Record the exact command and error.

[→ Check unexpected permission errors](permissions.md#q89){ .further }

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Verify ownership, membership and plot boundaries. Check overlapping protections or restrictions.
- Escalate unexpected plugin behavior to a Developer.

**Developer Troubleshooting**

- Review PlotSquared world settings and LuckPerms Creative contexts.
- Check FastAsyncWorldEdit integration and restrictions. Review console errors.

**Handled by** · Moderator → Admin → Developer

**References** · [PlotSquared](../plugins/worlds-and-building/plotsquared.md) · [FastAsyncWorldEdit](../plugins/worlds-and-building/fastasyncworldedit.md) · [Worlds and protections](../learning/admins/mod6.md)

</div>

</details>

<details class="trouble-case" id="q46" markdown="1">
<summary>46 · Events and minigames</summary>

**What issue is the player experiencing with an event or minigame?**

<div class="trouble-option" id="q46-a" markdown="1">

**A. Cannot find an event**

1. Identify the event, scheduled date and time. Confirm publication and public visibility.
2. Contact the event organizer if needed.

</div>

<div class="trouble-option" id="q46-b" markdown="1">

**B. Cannot register for an event**

1. Check registration is open, participation requirements and signup limits.
2. Record the exact error. Escalate unexpected registration failures to a Developer.

</div>

<div class="trouble-option" id="q46-c" markdown="1">

**C. Cannot join an active event**

1. Confirm the event has started. Check registration and access requirements with the event organizer.
2. Escalate unexpected access issues to a Developer.

</div>

<div class="trouble-option" id="q46-d" markdown="1">

**D. A minigame mechanic is malfunctioning**

1. Identify the minigame and mechanic. Document expected and actual behavior.
2. Notify the event organizer and escalate technical issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review [EventBridge on Paper](../plugins/server-and-infrastructure/eventbridge.md) for event status, registration and participation records.
- Check destination server and world access. Review the applicable game add-on configuration.
- Investigate Velocity and Paper console errors. Check [EventBridge on Velocity](../plugins/proxy/eventbridge.md) for transfer issues and the Paper add-on documentation for game issues.

**Handled by** · Moderator → Event organizer / Developer

**References** · [EventBridge on Velocity](../plugins/proxy/eventbridge.md) · [EventBridge on Paper](../plugins/server-and-infrastructure/eventbridge.md) · [Plugin development](../learning/developers/mod3.md)

</div>

</details>

<details class="trouble-case" id="q47" markdown="1">
<summary>47 · Restricted server and world access</summary>

**Is the player authorized to access the restricted server or world?**

<div class="trouble-option" id="q47-a" markdown="1">

**A. No, access is restricted**

1. Explain that the destination requires authorization. Refer access requests to a Server Lead.

</div>

<div class="trouble-option" id="q47-b" markdown="1">

**B. Yes, they have been granted access**

1. Confirm who authorized access and the intended server or world.
2. Collect the exact denial message and escalate to a Developer.

</div>

<div class="trouble-option" id="q47-c" markdown="1">

**C. Unsure whether they have access**

1. Confirm the purpose of the request. Contact the staff member responsible for the project or event.
2. Refer unresolved authorization questions to a Server Lead.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review EventBridge access restrictions, applicable world restrictions, LuckPerms groups and contexts.
- Check for expired temporary permissions. Verify authorization before modifying access.

**Handled by** · Moderator → Developer / Server Lead

**References** · [Chain of command](../documentation/staff-roles-responsibilities.md#21-chain-of-command) · [EventBridge](../plugins/server-and-infrastructure/eventbridge.md) · [Permission contexts](../learning/developers/mod7.md#rank-contexts)

</div>

</details>

### Lag and performance

<details class="trouble-case" id="q48" markdown="1">
<summary>48 · Lag and performance</summary>

**Who is experiencing the lag?**

Ask what slows down. Examples include low FPS, screen freezing, rubber-banding, delayed movement or blocks, slow mobs, delayed commands or chat and slow chunk loading.

[A. Only one player](#q49){ .route }

[B. Several players in the same location](#q50){ .route }

[C. Multiple players across one server](#q51){ .route }

[D. Multiple players across the network](#q52){ .route }

<div class="trouble-option" id="q48-e" markdown="1">

**E. Unsure**

1. Ask other online players whether they see the same delays.
2. Identify affected servers, worlds and locations. Ask when it began and whether it is continuous or intermittent.
3. Choose the matching scope above.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Server operations](../learning/admins/mod5.md) · [Performance checks](../learning/admins/mod5.md#quick-server-checks)

</div>

</details>

<details class="trouble-case" id="q49" markdown="1">
<summary>49 · Individual performance</summary>

**What type of lag is the player experiencing?**

<div class="trouble-option" id="q49-a" markdown="1">

**A. Low FPS or screen freezing**

1. Lower render distance and graphics settings. Temporarily disable shaders and resource packs.
2. Compare a different location, single-player and other servers.

[→ If it happens in one area, check localized lag](#q50){ .further }

</div>

<div class="trouble-option" id="q49-b" markdown="1">

**B. Rubber-banding or delayed movement**

1. Check ping if available. Ask about internet connectivity and compare other Minecraft servers.
2. Check relevant anti-cheat alerts. Escalate persistent ERRSA-only issues to a Developer.

</div>

<div class="trouble-option" id="q49-c" markdown="1">

**C. Delayed block interactions, commands or chat**

1. Ask nearby players whether they see the delays. Check the affected player’s ping.
2. Compare the original area with another location on the same server.

[→ Several players in one location](#q50){ .further }

[→ Players across one server](#q51){ .further }

[→ Several servers affected](#q52){ .further }

</div>

<div class="trouble-option" id="q49-d" markdown="1">

**D. Slow chunk loading**

1. Temporarily lower render distance. Ask whether they are exploring new terrain.
2. Compare with an established area such as spawn. Escalate persistent ERRSA-only issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Developer if unresolved

**References** · [Server operations](../learning/admins/mod5.md) · [Reviewing flags](../learning/moderators/mod4.md)

</div>

</details>

<details class="trouble-case" id="q50" markdown="1">
<summary>50 · Localized lag</summary>

**What appears to be causing lag in the affected area?**

<div class="trouble-option" id="q50-a" markdown="1">

**A. Excessive entities such as mobs, boats, minecarts or dropped items**

1. Record the world, coordinates and entity types.
2. Check whether they belong to a farm or build or appear suspicious. Escalate to an Admin.

</div>

<div class="trouble-option" id="q50-b" markdown="1">

**B. Redstone machinery or automated farms**

1. Record the world and coordinates. Identify active clocks, machinery or large farms.
2. Note whether lag coincides with operation. Escalate to an Admin.

</div>

[C. Suspected intentional lag machine](../documentation/standard-procedures.md#329-lag-machines){ .route }

<div class="trouble-option" id="q50-d" markdown="1">

**D. No obvious cause**

1. Record the world and coordinates. Check whether performance improves away from the location.
2. Escalate to an Admin.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Inspect the location and run `/spark tps` and `/spark health` on the affected server.
- Investigate unusual entity concentrations and machinery. Document findings before taking corrective action.
- Escalate unresolved performance issues to a Developer.

**Developer Troubleshooting**

- Review spark profiles for entity ticking, block entities, redstone, chunk activity and plugin costs.
- Verify performance after corrective action.

**Handled by** · Moderator → Admin → Developer

**References** · [Performance checks](../learning/admins/mod5.md#quick-server-checks) · [Server operations](../learning/admins/mod5.md) · [Lag machines](../documentation/standard-procedures.md#329-lag-machines)

</div>

</details>

<details class="trouble-case" id="q51" markdown="1">
<summary>51 · Server performance</summary>

**What type of performance issue is affecting the server?**

<div class="trouble-option" id="q51-a" markdown="1">

**A. Delayed blocks, mobs or general gameplay**

1. Confirm multiple reports. Record the affected server and when delays began.
2. Escalate to an Admin for performance checks.

</div>

<div class="trouble-option" id="q51-b" markdown="1">

**B. Periodic freezing or lag spikes**

1. Record frequency, timestamps and activities immediately before each spike for log comparison.
2. Escalate to an Admin.

</div>

<div class="trouble-option" id="q51-c" markdown="1">

**C. Severe lag making the server unplayable**

1. Immediately notify a Developer or Server Lead. Collect available performance information.
2. Follow the Server Crashes procedure if the server becomes unresponsive or crashes.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Run `/spark tps` to check TPS and MSPT. Run `/spark health` for overall server health.
- Check player counts, loaded chunks and entity counts. Identify sustained versus temporary issues.
- Give relevant readings and timestamps to a Developer.

**Developer Troubleshooting**

- Collect and analyze a spark profile while the issue is active. Check CPU, memory allocation and garbage collection.
- Identify resource-intensive plugins, entities, block entities and scheduled tasks.
- Check recent changes, console warnings and hosting limitations. Verify improvement after corrective action.

**Handled by** · Moderator → Admin → Developer / Server Lead

**References** · [Server operations](../learning/admins/mod5.md) · [Performance checks](../learning/admins/mod5.md#quick-server-checks) · [Server crashes](../documentation/standard-procedures.md#321-server-crashes)

</div>

</details>

<details class="trouble-case" id="q52" markdown="1">
<summary>52 · Network performance</summary>

**What performance issues are affecting the entire network?**

<div class="trouble-option" id="q52-a" markdown="1">

**A. High ping or delayed interactions across several servers**

1. Confirm reports from different servers and compare Java and Bedrock.
2. Ask whether affected players share an internet provider or campus network. Escalate to a Developer.

</div>

[B. Multiple players time out or disconnect](#q32){ .route }

<div class="trouble-option" id="q52-c" markdown="1">

**C. Only ERAU campus network users are affected**

1. Check whether players outside the campus network see similar issues. Try another network if available.
2. Notify a Developer of the findings. Recommend ERAU IT if isolated to the campus network.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Velocity resource usage and logs. Compare TPS and MSPT across servers to isolate individual server issues.
- Investigate network connectivity between Velocity and the servers.
- Check Apex Hosting for service disruptions. Review recent proxy settings and plugin changes. Contact Apex support if needed.

**Handled by** · Moderator → Developer / Server Lead

**References** · [Server architecture](../learning/developers/mod1.md) · [Apex Hosting](../tools/apex-hosting/index.md) · [Performance checks](../learning/admins/mod5.md#quick-server-checks)

</div>

</details>

### Claims and protections

<details class="trouble-case" id="q53" markdown="1">
<summary>53 · Claims and world protections</summary>

**What issue is the player experiencing?**

Confirm world, coordinates and error. Identify the protection system. GriefPrevention manages Survival land claims, WorldGuard protects server regions and PlotSquared manages Creative plots.

[A. Cannot build, open containers or interact with blocks](#q54){ .route }

[B. Cannot create, expand or manage a claim](#q55){ .route }

[C. Missing claim or suspected protection bypass](#q56){ .route }

[D. Cannot build in Creative](#q45){ .route }

[E. Suspected griefing or theft](../documentation/standard-procedures.md#327-griefing-or-theft){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Worlds and protections](../learning/admins/mod6.md) · [GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md) · [WorldGuard](../plugins/worlds-and-building/worldguard.md) · [PlotSquared](../plugins/worlds-and-building/plotsquared.md)

</div>

</details>

<details class="trouble-case" id="q54" markdown="1">
<summary>54 · Protection and trust</summary>

**Where is the player attempting to build or interact?**

These steps apply to **[GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md)**. Trust levels and protection rules may differ for [Guilds](../plugins/gameplay-and-progression/guilds.md).

<div class="trouble-option" id="q54-a" markdown="1">

**A. Within a player’s land claim**

1. Inspect the claim with a wooden hoe. Confirm ownership and boundaries.
2. Stand inside the affected claim and run `/trustlist`.
3. Check the required trust level for the action. If more access is needed, have the claim owner grant the appropriate level.
4. If the player already has sufficient trust, escalate to an Admin.

| Command | Access granted |
| --- | --- |
| `/accesstrust <player>` | Doors, buttons and levers |
| `/containertrust <player>` | Containers and basic interactions |
| `/trust <player>` | Building, breaking blocks and container access |

</div>

<div class="trouble-option" id="q54-b" markdown="1">

**B. Within a server-protected region**

1. Identify the location and action. Check whether the restriction is intentional and explain it to the player.
2. Escalate unexpected restrictions to an Admin.

</div>

<div class="trouble-option" id="q54-c" markdown="1">

**C. Within apparently unclaimed land**

1. Check the location is outside claims and check nearby protected regions.
2. Record the exact denial and escalate unexplained restrictions to an Admin.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Verify boundaries, subdivisions and trust assignments. Inspect WorldGuard regions, flags and overlapping protections.
- Escalate unexpected plugin behavior to a Developer.

**Handled by** · Moderator → Admin → Developer

**References** · [Worlds and protections](../learning/admins/mod6.md) · [GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md) · [Guilds](../plugins/gameplay-and-progression/guilds.md) · [WorldGuard](../plugins/worlds-and-building/worldguard.md)

</div>

</details>

<details class="trouble-case" id="q55" markdown="1">
<summary>55 · Claim management</summary>

**What is the player attempting to do?**

These steps apply to **[GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md)**. Trust levels and protection rules may differ for [Guilds](../plugins/gameplay-and-progression/guilds.md).

<div class="trouble-option" id="q55-a" markdown="1">

**A. Create or expand a claim**

1. Confirm the correct claiming tool. Run `/claimslist` to check available claim blocks.
2. Check proposed boundaries for overlap with another claim or protected region.
3. Record errors and escalate unexpected restrictions to an Admin.

</div>

<div class="trouble-option" id="q55-b" markdown="1">

**B. Locate or manage an existing claim**

1. Use `/claimslist` to locate the player’s claims. Inspect ownership and boundaries with a wooden hoe.
2. Check whether the area contains subdivisions.

[→ If the claim is missing, check claim history](#q56-a){ .further }

</div>

<div class="trouble-option" id="q55-c" markdown="1">

**C. Grant or remove another player’s access**

1. Confirm ownership. Have the owner stand inside the claim and run `/trustlist`.
2. Use the appropriate trust command to grant access. To remove access, have the owner run `/untrust <player>`.
3. Escalate unexpected behavior to an Admin.

[→ Review trust levels and commands](#q54-a){ .further }

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Run `/claimslist <player>`. Verify claim blocks, ownership and boundaries.
- Inspect subdivisions and overlapping protections. Escalate unexpected GriefPrevention behavior to a Developer.

**Handled by** · Moderator → Admin → Developer

**References** · [GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md) · [Guilds](../plugins/gameplay-and-progression/guilds.md) · [Worlds and protections](../learning/admins/mod6.md)

</div>

</details>

<details class="trouble-case" id="q56" markdown="1">
<summary>56 · Claim protection failures</summary>

**What happened to the player’s claim?**

These steps apply to **[GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md)**. Trust levels and protection rules may differ for [Guilds](../plugins/gameplay-and-progression/guilds.md).

<div class="trouble-option" id="q56-a" markdown="1">

**A. An existing claim disappeared**

1. Confirm the original owner’s username, world and coordinates. Inspect the location with a wooden hoe.
2. Have the player run `/claimslist`. Ask when the claim was last known to be active. Escalate to an Admin.

</div>

<div class="trouble-option" id="q56-b" markdown="1">

**B. Another player bypassed protections**

1. Verify ownership and boundaries. Review `/trustlist`.
2. Identify the actions and approximate timestamps. Preserve evidence and escalate to an Admin.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Verify ownership, boundaries, subdivisions and trust. Review CoreProtect and previous staff actions involving the claim.
- Follow the Griefing or Theft procedure where applicable. Escalate suspected plugin failures or exploits to a Developer.

**Developer Troubleshooting**

- Review GriefPrevention configuration and stored claim data. Investigate bypass permissions and plugin conflicts.
- Check recent changes and logs. Reproduce unexpected behavior on the Testing Server where appropriate.

**Handled by** · Moderator → Admin → Developer

**References** · [GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md) · [Guilds](../plugins/gameplay-and-progression/guilds.md) · [CoreProtect](../plugins/permissions-and-moderation/coreprotect.md) · [Griefing or theft](../documentation/standard-procedures.md#327-griefing-or-theft)

</div>

</details>

### Items and inventories

<details class="trouble-case" id="q57" markdown="1">
<summary>57 · Missing items and inventory</summary>

**How did the player lose their items?**

Record username, world, coordinates and when the items were last accounted for. Collect descriptions, quantities, enchantments and relevant screenshots.

> **Important**<br>
> Avoid promising replacements or issuing compensation before investigation. Replacing unaccounted-for originals can duplicate property.

[A. Inventory changed after switching worlds or servers](#q58){ .route }

[B. Items lost after death, dropping or a portal transfer](#q59){ .route }

[C. Items disappeared from an inventory or container](#q60){ .route }

[D. Suspected theft](../documentation/standard-procedures.md#327-griefing-or-theft){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Admin initially

**References** · [Item recovery](../learning/admins/mod4.md) · [Griefing or theft](../documentation/standard-procedures.md#327-griefing-or-theft)

</div>

</details>

<details class="trouble-case" id="q58" markdown="1">
<summary>58 · World inventories</summary>

**When did the player’s inventory change or disappear?**

<div class="trouble-option" id="q58-a" markdown="1">

**A. After switching worlds**

1. Identify the original and current worlds. Check whether Multiverse-Inventories groups them together.
2. Have the player return to the original world and check their inventory. Escalate to an Admin if it remains missing.

</div>

<div class="trouble-option" id="q58-b" markdown="1">

**B. After switching servers**

1. Identify both servers. Explain that inventories are independent between servers and **will not transfer when switching servers**.
2. Have the player return to their original server. Escalate to an Admin if the original inventory remains missing.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Verify the world and inventory group. Inspect the inventory and Ender Chest using InvSee++.
- Review activity and CoreProtect logs. Escalate suspected synchronization issues or corruption to a Developer.

**Developer Troubleshooting**

- Review Multiverse-Inventories configuration and inventory groups. Inspect relevant player data and available backups.
- Check for plugin conflicts and inventory loading or saving errors. Verify the original inventory before any authorized restoration.

**Handled by** · Moderator → Admin → Developer

**References** · [Item recovery](../learning/admins/mod4.md) · [Worlds and protections](../learning/admins/mod6.md) · [Multiverse-Inventories](../plugins/worlds-and-building/multiverse-inventories.md) · [InvSee++](../plugins/permissions-and-moderation/invseeplusplus.md)

</div>

</details>

<details class="trouble-case" id="q59" markdown="1">
<summary>59 · Lost items</summary>

**How were the items lost?**

<div class="trouble-option" id="q59-a" markdown="1">

**A. The player died**

1. Identify the location and circumstances. Ask whether they returned to the death location or someone else collected the drops.
2. Check if the death occurred during PvP. Escalate suspected abnormal loss to an Admin.

</div>

<div class="trouble-option" id="q59-b" markdown="1">

**B. The player accidentally dropped items**

1. Identify the location and time. Check whether the items despawned, were destroyed or were collected by another player.
2. Escalate suspected abnormal loss to an Admin.

</div>

<div class="trouble-option" id="q59-c" markdown="1">

**C. Items passed through the End exit portal**

1. Explain that items passing through the End exit portal are redirected to **Shulker Bay**.
2. Have the player check Shulker Bay. Escalate to an Admin if they cannot locate the items.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Review relevant CoreProtect history. Investigate drops, pickups and container transactions.
- Determine whether originals still exist and whether restoration is justified. Escalate suspected plugin failures to a Developer.

**Developer Troubleshooting**

- Investigate item-handling plugins and server logs. Review ERRSA-MC-Core handling of End portal transfers and PvP drops.
- Reproduce unexpected behavior on the Testing Server where appropriate.

**Handled by** · Moderator → Admin → Developer

**References** · [Item recovery](../learning/admins/mod4.md) · [ERRSA-MC-Core](../plugins/server-and-infrastructure/errsa-mc-core.md) · [CoreProtect](../plugins/permissions-and-moderation/coreprotect.md)

</div>

</details>

<details class="trouble-case" id="q60" markdown="1">
<summary>60 · Missing items</summary>

**Where did the items disappear from?**

<div class="trouble-option" id="q60-a" markdown="1">

**A. Player inventory or Ender Chest**

1. Ask when the items were last present and whether the player switched worlds, died or disconnected unexpectedly.
2. Check other inventories and storage. Escalate unexplained losses to an Admin.

</div>

<div class="trouble-option" id="q60-b" markdown="1">

**B. A container, shulker box, armor stand or item frame**

1. Locate the exact storage or display. Check claim coverage and who had access.
2. Escalate to an Admin.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Review CoreProtect history for item movement, container transactions and entity interactions. Use InvSee++ to check relevant inventories and Ender Chests.
- Verify claim ownership and trust. Determine whether the originals can be recovered. Follow the Griefing or Theft procedure when applicable.

**Developer Troubleshooting**

- Check for plugin-related removal or inventory corruption. Review logs, player data and backups.
- Assist with authorized recovery of items containing custom or complex data.

**Handled by** · Moderator → Admin → Developer

**References** · [Item recovery](../learning/admins/mod4.md) · [InvSee++](../plugins/permissions-and-moderation/invseeplusplus.md) · [CoreProtect](../plugins/permissions-and-moderation/coreprotect.md) · [Griefing or theft](../documentation/standard-procedures.md#327-griefing-or-theft)

</div>

</details>

### Teleportation, homes and warps

<details class="trouble-case" id="q61" markdown="1">
<summary>61 · Teleportation, homes and warps</summary>

**What teleportation issue is the player experiencing?**

Confirm the command or menu, current world, destination and exact error. Check applicable cooldowns, costs and restrictions.

[A. Cannot create, access or manage a home](#q62){ .route }

[B. Cannot access a warp or use /wild](#q63){ .route }

[C. Cannot send or accept teleportation requests](#q64){ .route }

[D. Permission-related error](permissions.md#q89){ .route }

[E. Disconnects during teleportation](#q28){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Teleportation commands](../learning/fundamentals/mod4.md#teleportation-commands)

</div>

</details>

<details class="trouble-case" id="q62" markdown="1">
<summary>62 · Homes</summary>

**What issue is the player experiencing with their homes?**

<div class="trouble-option" id="q62-a" markdown="1">

**A. Cannot create a home**

1. Check `/sethome <name>`, whether the player has reached their home limit and whether the world allows homes.
2. Collect the exact error.

</div>

<div class="trouble-option" id="q62-b" markdown="1">

**B. Cannot teleport to an existing home**

1. Use `/home` to review available homes and confirm the correct name.
2. Check cooldowns and restrictions. Escalate unexpected failures to a Developer.

</div>

<div class="trouble-option" id="q62-c" markdown="1">

**C. An existing home is missing**

1. Identify the original name and approximate location. Ask whether the player deleted or overwrote the home.
2. Check for a recent account transfer. Escalate unexplained losses to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review stored EssentialsX home data, home limits and LuckPerms permissions.
- Check world-specific restrictions, plugin conflicts and player data issues.

**Handled by** · Moderator → Developer

**References** · [EssentialsX](../plugins/server-and-infrastructure/essentials.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q63" markdown="1">
<summary>63 · Warps and random teleportation</summary>

**What issue is the player experiencing?**

<div class="trouble-option" id="q63-a" markdown="1">

**A. Cannot access a specific warp**

1. Confirm the warp name and destination. Open `/warp` and locate the entry.
2. Check rank requirements, cooldowns and access restrictions. Compare another eligible player.
3. Escalate unexpected failures to a Developer.

</div>

<div class="trouble-option" id="q63-b" markdown="1">

**B. Cannot use /wild**

1. Confirm the current world. Check cooldowns and restrictions.
2. Record the exact error and whether others are affected. Escalate unexpected failures to a Developer.

</div>

<div class="trouble-option" id="q63-c" markdown="1">

**C. Teleported to an incorrect or unsafe location**

1. Record the command or menu option, world and destination coordinates.
2. Help the player return to safety and escalate unexpected behavior to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review WarpGUI, Wild and Essentials settings as applicable. Verify warp locations and destination world availability.
- Check LuckPerms permissions and cooldown bypasses. Review random teleportation boundaries and safe-location checks.
- Investigate relevant console errors.

**Handled by** · Moderator → Developer

**References** · [WarpGUI](../plugins/gameplay-and-progression/warpgui.md) · [WildRTP](../plugins/gameplay-and-progression/wild.md) · [EssentialsX](../plugins/server-and-infrastructure/essentials.md)

</div>

</details>

<details class="trouble-case" id="q64" markdown="1">
<summary>64 · Player teleportation</summary>

**What issue is the player experiencing with teleportation requests?**

<div class="trouble-option" id="q64-a" markdown="1">

**A. Cannot send a request**

1. Check `/tpa <username>` or `/tpahere <username>`. Confirm the recipient is online on the same server.
2. Verify the username, including the `.` prefix for Bedrock players. Check cooldowns and restrictions.

</div>

<div class="trouble-option" id="q64-b" markdown="1">

**B. Cannot accept a request**

1. Confirm they received the request. Use `/tpaccept`.
2. Check for expiration or cancellation. Have the sender submit a new request if needed.

</div>

<div class="trouble-option" id="q64-c" markdown="1">

**C. Accepted the request but teleportation failed**

1. Check whether either player moved during the countdown or disconnected.
2. Check destination restrictions or unsafe locations. Escalate unexpected failures to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Essentials teleportation settings, cooldowns, delays and request expiration.
- Verify LuckPerms permissions and contexts. Investigate world restrictions, conflicts and console errors.

**Handled by** · Moderator → Developer

**References** · [EssentialsX](../plugins/server-and-infrastructure/essentials.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

### Ranks and rewards

<details class="trouble-case" id="q65" markdown="1">
<summary>65 · Ranks and rewards</summary>

**What issue is the player experiencing with rank progression?**

Confirm the username and any recent account transfer. Compare recorded playtime from `/playtime` or `/pt` with the rank, milestones and rewards in `/progression`.

[A. Playtime is missing or not increasing](#q66){ .route }

[B. Reached a milestone but did not rank up](#q67){ .route }

[C. Missing rewards or unlocked features](#q68){ .route }

[D. Incorrect rank in chat or the player list](#q69){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Rank Progression](../plugins/gameplay-and-progression/rank-progression.md) · [Rank progression guide](../learning/fundamentals/mod4.md#rank-progression)

</div>

</details>

<details class="trouble-case" id="q66" markdown="1">
<summary>66 · Playtime</summary>

**What issue is the player experiencing with their recorded playtime?**

<div class="trouble-option" id="q66-a" markdown="1">

**A. Playtime is not increasing**

1. Run `/pt` and record the time shown. Confirm the player is actively playing.
2. Check again after several minutes of active play. Escalate persistent issues to a Developer.

</div>

<div class="trouble-option" id="q66-b" markdown="1">

**B. Previous playtime is missing or incorrect**

1. Ask when the player last verified their playtime and whether they changed usernames or transferred accounts.
2. Collect screenshots or other evidence of prior playtime. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Rank Progression data, playtime tracking and AFK detection. Check usernames and UUIDs.
- Verify communication between [Rank Progression Proxy](../plugins/proxy/rank-progression-proxy.md) and [Rank Progression on Primary](../plugins/gameplay-and-progression/rank-progression.md). Check database and console errors.
- Verify previous records before correcting playtime.

**Handled by** · Moderator → Developer

**References** · [Rank Progression](../plugins/gameplay-and-progression/rank-progression.md)

</div>

</details>

<details class="trouble-case" id="q67" markdown="1">
<summary>67 · Rank progression</summary>

**Has the player reached the required playtime for their next rank?**

<div class="trouble-option" id="q67-a" markdown="1">

**A. Yes, but they have not been promoted**

1. Compare recorded playtime in `/pt` with the requirement in `/progression`.
2. Reconnect once. Escalate to a Developer if their rank remains unchanged.

</div>

<div class="trouble-option" id="q67-b" markdown="1">

**B. No, the required playtime has not been reached**

1. Explain the requirement and show them how to monitor it with `/progression`.

[→ Check disputed playtime](#q66){ .further }

</div>

[C. They received the rank but rewards are missing](#q68){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify stored playtime, progression data and configured milestones.
- Review LuckPerms groups and the `rank_progression` track. Check communication between [Rank Progression Proxy](../plugins/proxy/rank-progression-proxy.md) and the Primary plugin.
- Review failed promotion logs. Confirm the correct rank before any manual synchronization or correction.

**Handled by** · Moderator → Developer

**References** · [Rank Progression](../plugins/gameplay-and-progression/rank-progression.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q68" markdown="1">
<summary>68 · Rank rewards</summary>

**What type of rank reward is the player missing?**

<div class="trouble-option" id="q68-a" markdown="1">

**A. Access to a command or feature**

1. Verify the player’s rank and unlocked rewards in `/progression`. Collect the exact error.

[→ Check commands and permissions](permissions.md#q89){ .further }

</div>

<div class="trouble-option" id="q68-b" markdown="1">

**B. Items, tokens or other rewards**

1. Identify the reward and rank. Confirm the player reached the milestone and record when they were promoted.
2. Collect available evidence of the missing reward. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify progression data, LuckPerms assignments and configured rank rewards.
- Check failed reward commands, plugin errors and integrations.
- Confirm whether the reward was previously distributed before issuing a replacement.

**Handled by** · Moderator → Developer

**References** · [Rank Progression](../plugins/gameplay-and-progression/rank-progression.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q69" markdown="1">
<summary>69 · Rank display</summary>

**Where is the player’s rank displayed incorrectly?**

<div class="trouble-option" id="q69-a" markdown="1">

**A. In Minecraft chat**

1. Check `/progression` and identify the incorrect rank, prefix or title.
2. Request a screenshot of the affected message and reconnect once. Escalate persistent issues to a Developer.

</div>

<div class="trouble-option" id="q69-b" markdown="1">

**B. In the player list or above their username**

1. Check `/progression` and request a screenshot. Determine whether other players see the same issue.
2. Reconnect once and escalate persistent issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review LuckPerms groups, inheritance, weights and prefixes. Check TAB and EssentialsChat configurations.
- Verify PlaceholderAPI placeholders and competing Guilds, VIPBridge or other plugin metadata.
- Investigate synchronization between servers.

**Handled by** · Moderator → Developer

**References** · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md) · [TAB](../plugins/display-and-media/tab.md) · [EssentialsX Chat](../plugins/display-and-media/essentialschat.md) · [PlaceholderAPI](../plugins/server-and-infrastructure/placeholderapi.md)

</div>

</details>

### Economy and chest shops

<details class="trouble-case" id="q70" markdown="1">
<summary>70 · Economy and chest shops</summary>

**What economy-related issue is the player experiencing?**

Confirm the username, transaction, item, quantity and approximate time. Collect relevant errors or screenshots.

> **Important**<br>
> If money or items have already moved, stop retries until staff review the transaction.

[A. Cannot sell diamonds to the server](#q71){ .route }

[B. Missing money, incorrect balance or payment issues](#q72){ .route }

[C. Cannot create, manage or remove a chest shop](#q73){ .route }

[D. Cannot purchase or sell items through a chest shop](#q74){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Economy and shops](../learning/fundamentals/mod4.md#economy-shops) · [QuickShop-Hikari](../plugins/gameplay-and-progression/quickshop-hikari.md)

</div>

</details>

<details class="trouble-case" id="q71" markdown="1">
<summary>71 · Diamond sales to the server</summary>

**What issue is the player experiencing when selling diamonds to the server?**

<div class="trouble-option" id="q71-a" markdown="1">

**A. Unsure how to sell diamonds**

1. Use `/sell` or interact with the Diamond Trader NPC at spawn.
2. The server accepts diamonds only. Diamond tools, weapons and armor do not qualify. Player-run shops have their own listings.

</div>

<div class="trouble-option" id="q71-b" markdown="1">

**B. Cannot sell diamonds**

1. Confirm diamonds are in their inventory and they are in Survival.
2. If nothing was deducted, try the other selling method. Collect errors and escalate persistent failures to a Developer.

</div>

<div class="trouble-option" id="q71-c" markdown="1">

**C. Diamonds were removed but payment is missing**

1. Stop further transactions. Record the quantity and approximate sale time.
2. Check `/balance` and escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review ERRSA-MC-Core sales handling and the configured diamond exchange rate.
- Check Vault and Essentials economy integration, transaction records and console logs. Verify the outcome before compensation.

**Handled by** · Moderator → Developer

**References** · [ERRSA-MC-Core](../plugins/server-and-infrastructure/errsa-mc-core.md) · [Vault](../plugins/server-and-infrastructure/vault.md) · [EssentialsX](../plugins/server-and-infrastructure/essentials.md)

</div>

</details>

<details class="trouble-case" id="q72" markdown="1">
<summary>72 · Balances and payments</summary>

**What issue is the player experiencing with their money?**

<div class="trouble-option" id="q72-a" markdown="1">

**A. Cannot send money**

1. Check `/pay <username> <amount>` and the recipient’s name, including the Bedrock `.` prefix.
2. Use `/balance` to confirm funds. Collect errors and escalate persistent issues to a Developer.

</div>

<div class="trouble-option" id="q72-b" markdown="1">

**B. Money was deducted but the recipient didn’t receive it**

1. Ask both players to stop repeating the transaction. Record their usernames, amount and time.
2. Have both verify their balances. Escalate to a Developer.

</div>

<div class="trouble-option" id="q72-c" markdown="1">

**C. Balance is incorrect or missing**

1. Record the expected and current balance. Ask about purchases, sales, payments or a recent account transfer.
2. Collect supporting evidence and escalate unexplained discrepancies to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Essentials economy data and available transaction logs. Check Vault integration with the affected plugins.
- Compare names, UUIDs and transfers. Investigate failed or duplicated transactions. Verify the correct balance before adjusting it.

**Handled by** · Moderator → Developer

**References** · [EssentialsX](../plugins/server-and-infrastructure/essentials.md) · [Vault](../plugins/server-and-infrastructure/vault.md)

</div>

</details>

<details class="trouble-case" id="q73" markdown="1">
<summary>73 · Chest shop management</summary>

**What issue is the player experiencing with their chest shop?**

<div class="trouble-option" id="q73-a" markdown="1">

**A. Cannot create a chest shop**

1. Confirm they are in Survival and holding the intended item while interacting with a chest or barrel.
2. Verify funds for the creation cost. Check claim and region restrictions.
3. Collect errors and escalate unresolved creation issues to a Developer.

</div>

<div class="trouble-option" id="q73-b" markdown="1">

**B. Cannot modify or remove a shop**

1. Verify ownership and the selected shop. Ask about recent account transfers.
2. Collect errors and escalate unresolved issues to an Admin.

</div>

<div class="trouble-option" id="q73-c" markdown="1">

**C. An existing chest shop disappeared**

1. Record the world, coordinates and last known working time. Check whether the original container remains.
2. Escalate to an Admin.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Check ownership and claim protection. Review CoreProtect history for unauthorized removal.
- Escalate unexpected plugin behavior to a Developer.

**Developer Troubleshooting**

- Review QuickShop-Hikari configuration and stored shop data. Check creation costs, permissions and Vault integration with Essentials.
- Investigate ownership after account transfers and review relevant console errors.

**Handled by** · Moderator → Admin or Developer

**References** · [QuickShop-Hikari](../plugins/gameplay-and-progression/quickshop-hikari.md) · [GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md) · [Vault](../plugins/server-and-infrastructure/vault.md)

</div>

</details>

<details class="trouble-case" id="q74" markdown="1">
<summary>74 · Chest shop transactions</summary>

**What issue is the player experiencing when using a chest shop?**

<div class="trouble-option" id="q74-a" markdown="1">

**A. Cannot purchase items from a shop**

1. Confirm the shop sells that item and has enough stock.
2. Check the player’s funds, inventory space and applicable protections. Collect errors and escalate unresolved issues to a Developer.

</div>

<div class="trouble-option" id="q74-b" markdown="1">

**B. Cannot sell items to a shop**

1. Confirm the shop buys that item and the player’s item matches the listing.
2. Check shop storage space and owner funds. Collect errors and escalate unresolved issues to a Developer.

</div>

<div class="trouble-option" id="q74-c" markdown="1">

**C. Incorrect money or item transfer**

1. Stop retries. Record the shop location, owner, affected player, item, quantity, transaction amount and approximate time.
2. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review QuickShop-Hikari data and transaction logs. Verify item matching, stock and capacity.
- Review Vault and Essentials integration and potential claim protection conflicts. Verify the outcome before compensation.

**Handled by** · Moderator → Developer

**References** · [QuickShop-Hikari](../plugins/gameplay-and-progression/quickshop-hikari.md) · [Vault](../plugins/server-and-infrastructure/vault.md) · [EssentialsX](../plugins/server-and-infrastructure/essentials.md)

</div>

</details>

### Guilds and quests

<details class="trouble-case" id="q75" markdown="1">
<summary>75 · Guilds and quests</summary>

**What issue is the player experiencing?**

Confirm the username, guild or quest, player’s role or quest status and relevant messages or screenshots.

[A. Cannot create, join, leave or manage a guild](#q76){ .route }

[B. Guild claims or member permissions are malfunctioning](#q77){ .route }

[C. Guild XP, levels or rewards are incorrect](#q78){ .route }

[D. Cannot create, accept or complete a quest](#q79){ .route }

[E. Missing quest rewards or incorrect progress](#q80){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Guilds](../plugins/gameplay-and-progression/guilds.md) · [PlayerQuests](../plugins/gameplay-and-progression/playerquests.md)

</div>

</details>

<details class="trouble-case" id="q76" markdown="1">
<summary>76 · Guild management</summary>

**What issue is the player experiencing with their guild?**

<div class="trouble-option" id="q76-a" markdown="1">

**A. Cannot create a guild**

1. Check the required rank using `/progression`. Confirm they are not already a guild member.
2. Use the creation process through `/guilds`. Record errors and escalate unresolved issues to a Developer.

</div>

<div class="trouble-option" id="q76-b" markdown="1">

**B. Cannot join or leave a guild**

1. Verify current membership and any invitation or membership requirements.
2. Check whether a leadership position restricts leaving. Escalate unexpected restrictions to a Developer.

</div>

<div class="trouble-option" id="q76-c" markdown="1">

**C. Cannot manage members or settings**

1. Verify the player’s guild position and whether their role permits that action.
2. Check the Guilds requirements. Escalate unexpected behavior to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Guilds configuration, membership, leadership and internal permissions.
- Check LuckPerms and progression requirements. Investigate recent account transfers and console errors.

**Handled by** · Moderator → Developer

**References** · [Guilds](../plugins/gameplay-and-progression/guilds.md) · [Rank Progression](../plugins/gameplay-and-progression/rank-progression.md)

</div>

</details>

<details class="trouble-case" id="q77" markdown="1">
<summary>77 · Guild protections</summary>

**What issue is the player experiencing with their guild’s protections?**

<div class="trouble-option" id="q77-a" markdown="1">

**A. Cannot create, expand or manage a guild claim**

1. Verify the member’s role and guild claim requirements. Check overlapping claims or protected regions.
2. Record errors and escalate unresolved issues to an Admin.

</div>

<div class="trouble-option" id="q77-b" markdown="1">

**B. Members cannot build or interact within the guild claim**

1. Confirm the location belongs to the guild. Check membership and assigned permissions.
2. Check whether other members are affected. Escalate unexplained restrictions to an Admin.

</div>

<div class="trouble-option" id="q77-c" markdown="1">

**C. Unauthorized players can interact within a guild claim**

1. Record the world, coordinates, unauthorized actions and approximate times.
2. Preserve evidence and escalate to an Admin.

</div>

<div class="trouble-notes" markdown="1">

**Admin Troubleshooting**

- Verify claim ownership, boundaries and access. Review CoreProtect history and overlapping protections.
- Follow the Griefing or Theft procedure where applicable. Escalate suspected plugin failures to a Developer.

**Developer Troubleshooting**

- Review Guilds configuration and stored claims. Check membership and permission synchronization.
- Investigate GriefPrevention and WorldGuard conflicts. Review relevant console errors.

**Handled by** · Moderator → Admin → Developer

**References** · [Guilds](../plugins/gameplay-and-progression/guilds.md) · [GriefPrevention](../plugins/permissions-and-moderation/griefprevention.md) · [WorldGuard](../plugins/worlds-and-building/worldguard.md) · [Griefing or theft](../documentation/standard-procedures.md#327-griefing-or-theft)

</div>

</details>

<details class="trouble-case" id="q78" markdown="1">
<summary>78 · Guild progression</summary>

**What issue is the player experiencing with guild progression?**

<div class="trouble-option" id="q78-a" markdown="1">

**A. Guild XP is not increasing**

1. Verify active membership. Identify the activity and check its XP requirements.
2. Escalate unexplained discrepancies to a Developer.

</div>

<div class="trouble-option" id="q78-b" markdown="1">

**B. The guild has enough XP but has not leveled up**

1. Check the current guild XP and level through `/guilds`. Compare with the next level requirement.
2. Collect screenshots and escalate to a Developer.

</div>

<div class="trouble-option" id="q78-c" markdown="1">

**C. Guild rewards or features are missing**

1. Identify the expected reward or feature. Confirm eligibility and whether the reward has already been distributed.
2. Escalate unresolved issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review stored XP, progression data, configured sources, limits and level requirements.
- Investigate failed progression or reward events. Review integrations and console logs. Verify the correct progress before adjusting it.

**Handled by** · Moderator → Developer

**References** · [Guilds](../plugins/gameplay-and-progression/guilds.md)

</div>

</details>

<details class="trouble-case" id="q79" markdown="1">
<summary>79 · Quest management</summary>

**What issue is the player experiencing with quests?**

<div class="trouble-option" id="q79-a" markdown="1">

**A. Cannot create a quest**

1. Check creation requirements, required information, rewards, limits and restrictions.
2. Collect errors and escalate unresolved issues to a Developer.

</div>

<div class="trouble-option" id="q79-b" markdown="1">

**B. Cannot accept a quest**

1. Check availability, expiration and player eligibility. Check whether the player reached their active quest limit.
2. Escalate unexpected restrictions to a Developer.

</div>

<div class="trouble-option" id="q79-c" markdown="1">

**C. Cannot complete a quest**

1. Confirm acceptance and review the objectives. Check required items and actions.

[→ Check incorrect progress or missing rewards](#q80){ .further }

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review PlayerQuests configuration, ownership, status, expiration and completion requirements.
- Check permissions and dependencies. Investigate item matching or tracking errors and review logs.

**Handled by** · Moderator → Developer

**References** · [PlayerQuests](../plugins/gameplay-and-progression/playerquests.md)

</div>

</details>

<details class="trouble-case" id="q80" markdown="1">
<summary>80 · Quest progress and rewards</summary>

**What issue is the player experiencing with quest progress or rewards?**

<div class="trouble-option" id="q80-a" markdown="1">

**A. Progress is not updating**

1. Check that the quest is active and unexpired. Verify the objectives and identify which one fails to register.
2. Collect screenshots and escalate unresolved issues to a Developer.

</div>

<div class="trouble-option" id="q80-b" markdown="1">

**B. Completed quest with no reward**

1. Confirm completion, the expected rewards and quantities, and whether they were claimed.
2. Record the approximate completion time and escalate to a Developer.

</div>

<div class="trouble-option" id="q80-c" markdown="1">

**C. Incorrect or incomplete rewards**

1. Compare the advertised rewards with what the player received.
2. Collect screenshots and transaction information. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check quest progress, completion data, objective tracking and reward distribution.
- Review item and economy integrations and logs. Confirm what was already distributed before issuing replacements.

**Handled by** · Moderator → Developer

**References** · [PlayerQuests](../plugins/gameplay-and-progression/playerquests.md)

</div>

</details>

### Chat and voice

<details class="trouble-case" id="q81" markdown="1">
<summary>81 · Chat and proximity voice chat</summary>

**What communication issue is the player experiencing?**

Confirm the player’s edition, version, affected feature, whether others are affected and any relevant errors.

[A. Cannot send or receive chat messages](#q82){ .route }

[B. Messages are blocked or filtered](#q83){ .route }

[C. Cannot send or receive private messages](#q84){ .route }

[D. Cannot connect to proximity voice chat](#q85){ .route }

[E. Cannot hear or speak to other players](#q86){ .route }

[F. Rank or prefix is incorrect in chat](#q69){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [EssentialsX Chat](../plugins/display-and-media/essentialschat.md) · [Simple Voice Chat](../plugins/display-and-media/voicechat.md)

</div>

</details>

<details class="trouble-case" id="q82" markdown="1">
<summary>82 · Text chat</summary>

**What issue is the player experiencing with Minecraft chat?**

<div class="trouble-option" id="q82-a" markdown="1">

**A. Cannot send chat messages**

1. Check Minecraft chat settings and whether the player is muted. Record any rejection message.
2. Escalate unexplained restrictions to a Developer.

[→ If messages are filtered, check ChatFilter](#q83){ .further }

</div>

<div class="trouble-option" id="q82-b" markdown="1">

**B. Cannot see other players’ messages**

1. Check chat visibility and the ignore list. Determine whether all messages or one player’s messages are missing.
2. Reconnect once. Escalate persistent issues to a Developer.

</div>

<div class="trouble-option" id="q82-c" markdown="1">

**C. Messages are delayed or duplicated**

1. Check whether other players are affected and whether server performance has dropped.
2. Collect screenshots and timestamps. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review EssentialsChat and ChatFilter configuration, LuckPerms permissions and contexts.
- Check mute and ignore records, conflicts between chat plugins and console errors.

**Handled by** · Moderator → Developer

**References** · [EssentialsX Chat](../plugins/display-and-media/essentialschat.md) · [ChatFilter](../plugins/permissions-and-moderation/chatfilter.md) · [EssentialsX](../plugins/server-and-infrastructure/essentials.md)

</div>

</details>

<details class="trouble-case" id="q83" markdown="1">
<summary>83 · Chat filtering</summary>

**Why is the player’s message being blocked?**

<div class="trouble-option" id="q83-a" markdown="1">

**A. The message contains prohibited language or content**

1. Explain the applicable rule and why the restriction is intentional. Follow the moderation procedure when needed.

</div>

<div class="trouble-option" id="q83-b" markdown="1">

**B. Appropriate content is blocked**

1. Review the original message privately or through available staff logs. Identify the possible trigger and record the approximate time.
2. Escalate suspected false positives to a Developer.

</div>

<div class="trouble-option" id="q83-c" markdown="1">

**C. Multiple unrelated messages are blocked**

1. Check whether others are affected. Collect private examples and errors. Escalate to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Identify the triggered ChatFilter rule. Investigate false positives and plugin conflicts.
- Test adjustments on the Testing Server and confirm intended filtering still works.

**Handled by** · Moderator → Developer

**References** · [ChatFilter](../plugins/permissions-and-moderation/chatfilter.md) · [Inappropriate language](../documentation/standard-procedures.md#323-inappropriate-language)

</div>

</details>

<details class="trouble-case" id="q84" markdown="1">
<summary>84 · Private messages</summary>

**What issue is the player experiencing with private messages?**

<div class="trouble-option" id="q84-a" markdown="1">

**A. Cannot send private messages**

1. Check `/msg <username> <message>`. Verify the recipient is online on the same server and confirm the exact name including any Bedrock `.` prefix.
2. Check mute or messaging restrictions. Record the error without including the private message.

</div>

<div class="trouble-option" id="q84-b" markdown="1">

**B. Cannot receive private messages**

1. Check chat visibility, private messaging settings and whether either player ignored the other.
2. Compare other senders. Escalate unresolved technical issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review Essentials messaging settings and LuckPerms permissions and contexts.
- Check mute, ignore and messaging toggles. Investigate conflicts and console errors.

**Handled by** · Moderator → Developer

**References** · [EssentialsX](../plugins/server-and-infrastructure/essentials.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q85" markdown="1">
<summary>85 · Voice chat connection</summary>

**What prevents the player from connecting to proximity voice chat?**

<div class="trouble-option" id="q85-a" markdown="1">

**A. The mod is missing**

1. Explain that ERRSA uses Simple Voice Chat. Refer the player to the official download linked below.
2. Install the correct client version for their Minecraft version and mod loader. Restart Minecraft and reconnect.

</div>

<div class="trouble-option" id="q85-b" markdown="1">

**B. The mod is installed but disconnected**

1. Verify the correct mod is installed, loaded and compatible with the server.
2. Restart Minecraft and reconnect. Check whether other players are affected. Escalate persistent issues to a Developer.

</div>

<div class="trouble-option" id="q85-c" markdown="1">

**C. The player uses Bedrock Edition**

1. Explain that Simple Voice Chat requires a compatible Java Edition client mod. ERRSA’s proximity voice chat is unavailable through standard Bedrock Edition.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check [Simple Voice Chat on the proxy](../plugins/proxy/voicechat.md) and the [affected Paper server](../plugins/display-and-media/voicechat.md). Verify configuration, port assignments and UDP connectivity.
- Check client and server compatibility. Review console errors and connection logs.

**Handled by** · Moderator → Developer

**References** · [Simple Voice Chat](../plugins/display-and-media/voicechat.md) · [Simple Voice Chat download](https://modrinth.com/plugin/simple-voice-chat)

</div>

</details>

<details class="trouble-case" id="q86" markdown="1">
<summary>86 · Voice chat audio</summary>

**What audio issue is the player experiencing?**

<div class="trouble-option" id="q86-a" markdown="1">

**A. Cannot hear other players**

1. Confirm voice chat is connected. Check the output device, master and individual volumes and whether they deafened themselves.
2. Check proximity to other players or membership in the appropriate voice group.

</div>

<div class="trouble-option" id="q86-b" markdown="1">

**B. Other players cannot hear them**

1. Check microphone selection, mute status and push-to-talk or voice activation.
2. Use the built-in microphone test. Verify the operating system permits microphone access.

</div>

<div class="trouble-option" id="q86-c" markdown="1">

**C. Distorted, delayed or intermittent audio**

1. Compare other players. Check microphone volume and voice activation, then test the microphone in another application.
2. Check for network issues. Escalate persistent server-related issues to a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review voice configuration and connection logs. Check proximity distance and group settings.
- Investigate latency, packet loss, compatibility and plugin conflicts.

**Handled by** · Moderator → Developer

**References** · [Simple Voice Chat](../plugins/display-and-media/voicechat.md)

</div>

</details>

### PvP and other issues

<details class="trouble-case" id="q87" markdown="1">
<summary>87 · PvP</summary>

**What PvP issue is the player experiencing?**

<div class="trouble-option" id="q87-a" markdown="1">

**A. Cannot enable or disable PvP**

1. Confirm they are using `/pvp`. Check active cooldowns or combat restrictions.
2. Collect errors and escalate unexpected restrictions to a Developer.

</div>

<div class="trouble-option" id="q87-b" markdown="1">

**B. Cannot damage another player**

1. Confirm both players enabled PvP and are outside regions where PvP is disabled.
2. Check cooldowns and protections. Escalate unexpected behavior to a Developer.

</div>

<div class="trouble-option" id="q87-c" markdown="1">

**C. Damaged by another player despite PvP being disabled**

1. Record both usernames, the location and time. Establish how the damage occurred.
2. Preserve evidence and escalate to an Admin for investigation.

</div>

[D. Items did not drop correctly after a PvP death](#q59-a){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review PvPToggle configuration, player PvP states, WorldGuard flags, cooldowns and combat restrictions.
- Check ERRSA-MC-Core handling of PvP drops. Investigate conflicts and console errors.

**Handled by** · Moderator → Admin or Developer

**References** · [PvPToggle](../plugins/gameplay-and-progression/pvptoggle.md) · [WorldGuard](../plugins/worlds-and-building/worldguard.md) · [ERRSA-MC-Core](../plugins/server-and-infrastructure/errsa-mc-core.md)

</div>

</details>

<details class="trouble-case" id="q88" markdown="1">
<summary>88 · General player troubleshooting</summary>

**Is the player experiencing an issue the other sections did not cover?**

<div class="trouble-notes" markdown="1">

**Moderator Troubleshooting**

- Ask what the player tried, what they expected and what actually happened.
- Collect relevant screenshots, errors, locations and timestamps. Establish whether others are affected.
- Identify the plugin or mechanic using the Staff Wiki. Review its documentation or the Player Handbook.
- Escalate unresolved issues to the appropriate staff member.

| Issue | Contact |
| --- | --- |
| Player disputes, investigations or property recovery | Admin |
| Bugs, plugin failures or technical issues | Developer |
| Policy questions or exceptions | Server Lead |
| Game-breaking exploits | Developer and Server Lead immediately |

**Handled by** · Moderator → Appropriate staff member

**References** · [Player support](../learning/fundamentals/mod3.md) · [Plugin directory](../plugins/index.md) · [Player Handbook](https://errsa-minecraft-handbook.onrender.com/handbook.html) · [Chain of command](../documentation/staff-roles-responsibilities.md#21-chain-of-command)

</div>

</details>

## When to escalate

If the issue persists, use the [handoff checklist](index.md#handoff-checklist) and contact the role listed in the answer. Report active data loss, exploits or severe instability to a Developer and Server Lead immediately.
