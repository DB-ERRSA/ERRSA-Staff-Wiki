---
tags:
  - MOD
  - ADMIN
  - DEV
  - SERVER LEAD
---

# Player registration & verification

Use this guide for the rules, ERAU email verification and **PlayerInit**. Already registered? [Check connection and gameplay issues](common-issues.md#q13){ #connection }.

[← All troubleshooting guides](index.md){ .md-button .trouble-guide-back } &nbsp; [Quick reference ↓](#registration-quick-reference)

<div id="guide" class="trouble-wizard" data-start="q1" hidden aria-label="Player registration &amp; verification">
  <div class="trouble-wizard__top"><span class="trouble-wizard__eyebrow">Player registration &amp; verification</span><span class="trouble-wizard__progress"></span></div>
  <div class="trouble-wizard__content" aria-live="polite"></div>
  <div class="trouble-wizard__footer"><button type="button" class="trouble-wizard__back">← Previous question</button><button class="trouble-wizard__restart" type="button"><img class="trouble-refresh-icon" src="../../assets/images/refresh.svg" alt="" width="18" height="18">Start over</button></div>
</div>

## Registration quick reference

Open a topic to see every answer and its staff references.

<div class="trouble-find" hidden><input type="search" aria-label="Search this guide" placeholder="Search this guide"><span aria-live="polite"></span></div>

<details class="trouble-case" id="q1" markdown="1">
<summary>1 · Registration status</summary>

**Has the player previously completed registration on ERRSA Minecraft?**

If the player cannot reach ERRSA at all, start with the connection check even if they are new.

[A. Yes, they have played on this account before](common-issues.md#q13){ .route }

[B. No, they are new or still verifying](#q2){ .route }

[C. Cannot connect to the server at all](common-issues.md#q14){ .route }

[D. Changed Minecraft accounts or editions](#q11){ .route }

[E. Unsure](#q12){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Player onboarding video](https://www.youtube.com/watch?v=nrxG9c11pdo)

</div>

</details>

<details class="trouble-case" id="q2" markdown="1">
<summary>2 · Registration stage</summary>

**Where is the player stuck?**

[A. Cannot connect to the server](common-issues.md#q14){ .route }

[B. Cannot accept the server rules](#q3){ .route }

[C. Cannot begin registration using /register](#q4){ .route }

[D. Cannot submit their ERAU email](#q5){ .route }

[E. Submitted their email but verification is not progressing](#q6){ .route }

[F. Verified but still stuck in PlayerInit](#q7){ .route }

[G. Disconnected during registration](#q9){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator

**References** · [Player onboarding video](https://www.youtube.com/watch?v=nrxG9c11pdo) · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md)

</div>

</details>

<details class="trouble-case" id="q3" markdown="1">
<summary>3 · Accepting the rules</summary>

**What happens when the player tries to accept the server rules?**

<div class="trouble-option" id="q3-a" markdown="1">

**A. They don’t know how to accept the rules**

1. Ask the player to open Minecraft chat and read the displayed rules.
2. Have them click **Agree** or type `/agree`.
3. Confirm they receive the registration prompt.

</div>

<div class="trouble-option" id="q3-b" markdown="1">

**B. The Agree button does not work**

1. Have them type `/agree` manually.
2. If that works, continue registration. If it fails, follow the command checks below.

[→ Check an unresponsive /agree command](#q3-c){ .further }

</div>

<div class="trouble-option" id="q3-c" markdown="1">

**C. The /agree command does not work or produces an error**

1. Confirm the player is in PlayerInit.
2. Ask for the exact error message.
3. Have them disconnect and reconnect once.
4. If unresolved, ask a Developer to check PlayerInitialization.

</div>

[D. They accepted the rules but cannot proceed](#q4){ .route }

<div class="trouble-option" id="q3-e" markdown="1">

**E. They accidentally declined the rules**

1. Have the player reconnect.
2. Ask them to read and accept the rules normally.

</div>

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Developer if unresolved

**References** · [Rules and registration](../learning/developers/mod6.md#rules-and-registration) · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md)

</div>

</details>

<details class="trouble-case" id="q4" markdown="1">
<summary>4 · Starting registration</summary>

**What happens when the player tries to begin registration?**

<div class="trouble-option" id="q4-a" markdown="1">

**A. They don’t know how to begin**

1. Confirm they accepted the server rules.
2. Have them click **Register** or type `/register`.
3. Confirm they receive the prompt to enter their ERAU email.

</div>

<div class="trouble-option" id="q4-b" markdown="1">

**B. The Register button does not work**

1. Have them type `/register` manually.
2. If that works, continue registration. If it fails, check the command.

[→ Check an unresponsive /register command](#q4-c){ .further }

</div>

<div class="trouble-option" id="q4-c" markdown="1">

**C. The /register command does not respond or produces an error**

1. Confirm the player accepted the rules.
2. Record the exact error message.
3. Have them disconnect and reconnect once.
4. If unresolved, ask a Developer to check PlayerInitialization.

</div>

[D. They received the email prompt but cannot proceed](#q5){ .route }

[E. The server says they are already registered](#q10){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Developer if unresolved

**References** · [Rules and registration](../learning/developers/mod6.md#rules-and-registration) · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md)

</div>

</details>

<details class="trouble-case" id="q5" markdown="1">
<summary>5 · Email submission</summary>

**What happens when the player submits their ERAU email?**

> **Important**<br>
> Keep university email addresses, approval links and verification details private. Never ask for account credentials.

<div class="trouble-option" id="q5-a" markdown="1">

**A. They are unsure which email to use**

1. Explain that they must use their own Embry-Riddle email. Students typically use `@my.erau.edu`. Faculty and staff typically use `@erau.edu`.
2. Have them enter it in Minecraft chat only when the registration prompt is active.

</div>

<div class="trouble-option" id="q5-b" markdown="1">

**B. The address is rejected as invalid**

1. Have them check the spelling, domain and extra spaces privately.
2. Confirm they used their university address instead of a personal address.
3. Retry at the registration prompt. Escalate repeated rejections of a valid address to a Developer.

</div>

[C. Their email is already associated with another Minecraft account](#q10){ .route }

<div class="trouble-option" id="q5-d" markdown="1">

**D. They submitted their email but Minecraft did not respond**

1. Confirm the registration prompt was active when they entered the address.
2. Ask what appeared in chat after submission.
3. If nothing appeared, escalate to a Developer to check PlayerInitialization and database communication.

</div>

[E. The address was accepted but no verification email arrived](#q6-a){ .route }

<div class="trouble-notes" markdown="1">

**Handled by** · Moderator → Developer if unresolved

**References** · [Rules and registration](../learning/developers/mod6.md#rules-and-registration) · [Email validation](../learning/developers/mod6.md#email-validation)

</div>

</details>

<details class="trouble-case" id="q6" markdown="1">
<summary>6 · Email verification</summary>

**What happened after the player successfully submitted their email?**

<div class="trouble-option" id="q6-a" markdown="1">

**A. No verification email arrived**

1. Ask the player to check the address they entered privately, then check their inbox, junk and spam folders.
2. Confirm they stayed connected. If they left, use the interrupted registration guide.
3. Allow up to five minutes for the request to time out. Have them retry through the in-game prompt.
4. If it still fails, give a Developer the username and submission time.

[→ Check an interrupted request](#q9){ .further }

</div>

<div class="trouble-option" id="q6-b" markdown="1">

**B. They received the email but don’t know what to do**

1. Have the player open the email and verify that the Minecraft username matches their account.
2. If it matches, select **Approve**. If it does not match, leave the request unapproved and alert a Server Lead privately.
3. Return to Minecraft and wait for registration to finish.

</div>

[C. They approved the email but nothing happened](#q7){ .route }

[D. Verification was denied, invalid or timed out](#q8){ .route }

[E. They disconnected during verification](#q9){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check the registration status in MySQL and locate the matching Power Automate run.
- Check Microsoft 365 profile retrieval, the approval request and the database update for failures.

**Handled by** · Moderator → Developer if unresolved

**References** · [Email verification](../learning/developers/mod6.md#email-verification) · [Power Automate](../tools/power-automate/index.md) · [MySQL / phpMyAdmin](../tools/phpmyadmin/index.md)

</div>

</details>

<details class="trouble-case" id="q7" markdown="1">
<summary>7 · Post-verification</summary>

**What happened after the player approved their verification email?**

<div class="trouble-option" id="q7-a" markdown="1">

**A. They approved the email but Minecraft has not responded**

1. Confirm they selected **Approve** successfully.
2. Allow a short period for the registration system to process the approval.
3. Have them disconnect and reconnect once. Escalate to a Developer if unresolved.

</div>

<div class="trouble-option" id="q7-b" markdown="1">

**B. Minecraft confirmed approval but they are still in PlayerInit**

1. Have them disconnect and reconnect once.
2. Confirm whether they are still restricted to PlayerInit. Escalate to a Developer if unresolved.

</div>

[C. They reached spawn but cannot use normal commands or features](permissions.md#q89){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Confirm the MySQL registration status is `APPROVED` and review the corresponding Power Automate run.
- Verify LuckPerms promoted the player from `default` to `user`.
- Check PlayerInitialization console logs for errors, including the game mode change and teleport to spawn.

**Handled by** · Moderator → Developer if unresolved

**References** · [Approved status](../learning/developers/mod6.md#approved) · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md) · [Power Automate](../tools/power-automate/index.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

<details class="trouble-case" id="q8" markdown="1">
<summary>8 · Verification failure</summary>

**What verification error did the player receive?**

<div class="trouble-option" id="q8-a" markdown="1">

**A. Verification denied (DENIED)**

1. Ask whether the player accidentally selected **Deny** in the verification email.
2. Ask whether they disconnected during registration. Disconnecting while verification is pending automatically changes the status to `DENIED`.
3. Have them retry through the in-game prompts. Escalate if the issue persists.

</div>

<div class="trouble-option" id="q8-b" markdown="1">

**B. Invalid email (INVALID)**

1. Have the player verify the spelling and university domain privately.
2. Retry registration. Escalate continued rejection of a valid email to a Developer.

</div>

<div class="trouble-option" id="q8-c" markdown="1">

**C. Verification timed out (TIMEOUT)**

1. Explain that an unanswered verification request expires after five minutes.
2. Have the player resubmit their email at the prompt.
3. Ask them to approve the newest request within five minutes.

[→ If no email arrived, check delivery](#q6-a){ .further }

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review the player’s MySQL status and corresponding Power Automate run.
- For invalid email errors, check Microsoft 365 profile retrieval.
- Verify the approval response and database update. Review PlayerInitialization logs for unexpected behavior.

**Handled by** · Moderator → Developer if unresolved

**References** · [Registration status](../learning/developers/mod6.md#plugin-status-reading) · [Timeout](../learning/developers/mod6.md#timeout) · [Power Automate](../tools/power-automate/index.md)

</div>

</details>

<details class="trouble-case" id="q9" markdown="1">
<summary>9 · Interrupted registration</summary>

**When did the player disconnect during registration?**

<div class="trouble-option" id="q9-a" markdown="1">

**A. Before submitting their email**

1. Have them reconnect and follow the normal registration prompts.

</div>

<div class="trouble-option" id="q9-b" markdown="1">

**B. After submitting their email but before approving**

1. Explain that leaving during pending verification automatically changes the status to `DENIED`.
2. Have them reconnect and follow the current prompts.
3. If prompted to resubmit, approve the newest verification request.

</div>

<div class="trouble-option" id="q9-c" markdown="1">

**C. They approved the email while disconnected**

1. Have them reconnect. PlayerInitialization should read the updated `APPROVED` status and complete registration automatically.

[→ If they remain in PlayerInit, check post-verification](#q7){ .further }

</div>

[D. They repeatedly disconnect during registration](common-issues.md#q25){ .route }

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review the current MySQL registration status and compare disconnection and approval timestamps.
- Review Power Automate run history. Verify PlayerInitialization processes the existing registration on reconnection.

**Handled by** · Moderator → Developer if unresolved

**References** · [Interrupted registration](../learning/developers/mod6.md#player-leaves-during-registration) · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md) · [Power Automate](../tools/power-automate/index.md)

</div>

</details>

<details class="trouble-case" id="q10" markdown="1">
<summary>10 · Existing registration and account conflicts</summary>

**Why is the player attempting to register again?**

<div class="trouble-option" id="q10-a" markdown="1">

**A. They registered with another Minecraft account**

1. Explain that ERRSA permits one Minecraft account per player.
2. Ask whether they still have access to the original account.

[→ If they want to change accounts, review a transfer](#q11){ .further }

</div>

<div class="trouble-option" id="q10-b" markdown="1">

**B. They played on the same account but are prompted to register again**

1. Confirm their current Minecraft username and edition.
2. Ask whether they changed their Minecraft username since registering. If so, determine the original username they registered with.
3. Ask them to hold off on registering again until a Developer checks the issue.
4. Escalate to a Developer with both names if available.

</div>

<div class="trouble-option" id="q10-c" markdown="1">

**C. They have never registered but their email is already associated with an account**

1. Ask them to check privately that they entered their email correctly.
2. Ask whether they previously joined using a different Minecraft account or edition.
3. Refer an unexplained conflict to a Developer or Server Lead. Do not disclose information about the associated account.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Review existing MySQL records. Compare usernames, UUIDs, registration statuses and LuckPerms assignments.
- Check for duplicate registrations or unauthorized email use. Follow the registration abuse procedure if the evidence warrants it.

**Handled by** · Moderator → Developer / Server Lead

**References** · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md) · [Registration abuse](../documentation/standard-procedures.md#3211-registration-abuse-eligibility-circumvention)

</div>

</details>

<details class="trouble-case" id="q11" markdown="1">
<summary>11 · Account transfers</summary>

**What type of account transfer is the player requesting?**

<div class="trouble-option" id="q11-a" markdown="1">

**A. Between Java and Bedrock Edition**

1. Explain that ERRSA permits one Minecraft account per player.
2. Collect the original and new Minecraft usernames privately.
3. Explain that only one account will retain access following the transfer.
4. Create a player log with the **original Minecraft username**, new username and reason for the transfer.
5. Escalate to a Server Lead for approval and coordination.

</div>

<div class="trouble-option" id="q11-b" markdown="1">

**B. Between two accounts of the same edition**

1. Ask why the player needs to change accounts.
2. Collect the original and new Minecraft usernames privately.
3. Explain that only one account will retain access following an approved transfer.
4. Create a player log with the **original Minecraft username**, new username and reason for the transfer.
5. Escalate to a Server Lead for review and approval.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Verify the original account’s registration and UUID. Review existing player logs for previous transfers.
- Coordinate the approved migration with the Server Lead. Account for inventories, Ender Chests, permissions, ranks, land claims, **chest shop ownership**, economy balances, playtime, rank progression, guild membership and guild ownership.
- **Transfer all existing player logs and disciplinary records from the original account to the new account.** Preserve the complete history and original record IDs.
- Verify that the new account has the full history and only the authorized account retains access.
- Update the transfer log with the outcome and explicitly record the **original Minecraft username**.

**Handled by** · Moderator → Server Lead → Developer

**References** · [Incident records](../documentation/logging-documentation.md#44-incident-records) · [Player logs](../learning/moderators/mod6.md)

</div>

</details>

<details class="trouble-case" id="q12" markdown="1">
<summary>12 · Unknown registration status</summary>

**What does the player currently see?**

[A. They cannot connect to the server](common-issues.md#q14){ .route }

[B. Server rules or registration instructions](#q2){ .route }

[C. Email verification prompt](#q6){ .route }

[D. Previously registered but returned to PlayerInit](#q10-b){ .route }

[E. Spawn or a normal gameplay world](common-issues.md#q13){ .route }

<div class="trouble-option" id="q12-f" markdown="1">

**F. They are unsure or cannot describe their screen**

1. Request a screenshot with private information hidden. If their registration status is still unclear, contact a Developer.

</div>

<div class="trouble-notes" markdown="1">

**Developer Troubleshooting**

- Check the MySQL registration record and assigned LuckPerms groups.
- Review PlayerInitialization console logs if needed.

**Handled by** · Moderator → Developer if unresolved

**References** · [PlayerInitialization](../plugins/server-and-infrastructure/playerinitialization.md) · [LuckPerms](../plugins/permissions-and-moderation/luckperms.md)

</div>

</details>

## When to escalate

If the issue persists, use the [handoff checklist](index.md#handoff-checklist) and contact the role listed in the answer. Report active data loss, exploits or severe instability to a Developer and Server Lead immediately.
