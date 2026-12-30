---
tags:
  - DEV
  - SERVER LEAD
---

# Module 7 · Permission Management

Managing permissions is an important part of operating ERRSA MC. Permissions allow different groups of players to have different levels of access across the server.

This makes it possible to create separate environments, such as the Survival and Creative worlds, where each world requires different commands and features respectively. It also allows us to separate staff permissions from regular player permissions or unlock additional commands and features through player level progression systems.

---

## LuckPerms Overview

ERRSA MC uses the plugin [LuckPerms](../../plugins/permissions-and-moderation/luckperms.md#what-is-luckperms){ data-preview } for permission management. LuckPerms provides in-game commands for promotions & demotions, managing group & permissions, and much more. It also features an online visual editor for reviewing and modifying the permission structure.

Because ERRSA MC operates as a network, [LuckPerms](../../plugins/proxy/luckperms.md){ data-preview } connects through the proxy and communicates with each
individual Paper server. Permission data is stored centrally in our [SQL database](../../tools/phpmyadmin/index.md){ data-preview },
allowing player groups and permissions to remain consistent regardless of which server they join.

There is one exception to this setup: the testing server.

The testing server is specifically intended for developers and staff members working alongside the development team to test plugins, make config changes, and investigate potential bugs. For this reason, LuckPerms is configured separately on the testing server. This allows permissions to be modified freely without affecting the permission structure on the live servers.

---

## Roles, Permissions & Tracks

Roles, permissions, and tracks are the foundation of LuckPerms.

### Permissions

Permissions are individual nodes that grant or restrict access to specific commands or features.

For example:

- `essentials.kick` grants access to the `/kick` command.
- `essentials.mute.exempt` prevents a player from being muted.

Every plugin may have a slightly different permission structure, but will typically always start with the plugin's name. Refer to the plugin's documentation for finding out what their permissions are.

### Groups (Roles)

Groups, commonly referred to as roles or ranks, are collections of permissions that can be assigned as a single package.

For example, a `Moderator` group contains the permissions needed for moderation-related actions, such as kicking, muting, and banning players. Rather than assigning each permission individually, a staff member can simply be assigned the Moderator group and receive all of its associated permissions.

### Tracks

Tracks are used to organize groups together into a defined linear order.

For example, the staff track follows this progression:

`Moderator → Admin → Developer → Server Lead`

Rather than manually assigning each new group, players can be promoted or demoted along a track using:

`/lp user <username> [promote|demote] <track_name>`

LuckPerms automatically moves the player to the next or previous group in the specified track.

This is also how our playtime rank progression works. When a player reaches a playtime milestone, the system promotes them along the `rank_progression` track without needing to know which rank they currently have or what their next rank should be.

### Direct Player Permissions

Permissions do not have to be assigned through a group. They can also be applied directly to individual players.

This is useful when a specific player needs access to a command, feature, or prefix (display name tag) without requiring an entirely new group.

For example, our custom [Guilds plugin](../../plugins/gameplay-and-progression/guilds.md#what-is-guilds){ data-preview } applies LuckPerms prefixes directly to players to display their guild tags next to their usernames. This avoids creating hundreds of unnecessary groups just to display individual player prefixes.

For a reference on the roles and tracks currently used on ERRSA MC, see [Server Fundamentals · Module 1](../fundamentals/mod1.md#luckperms-tracks-roles){ data-preview }. This section explains the purpose of each group rather than listing every individual permission.

!!! info "Viewing role permissions"
    The Staff Wiki includes permission references on the [Staff Permissions page](../../plugins/staff-permissions.md){ data-preview } and individual [plugin documentation pages](../../plugins/index.md){ data-preview }. While these pages are updated automatically by the [Wiki-Sync Feature (part of ERRSA-MC-Core)](../../plugins/server-and-infrastructure/errsa-mc-core.md#what-is-errsa-mc-core){ data-preview }, they may not always reflect the live server configuration.

    For the most accurate information, use the LuckPerms editor once you have access. It displays the live permission data for all groups, including non-staff roles. It can accessed in-game using `/lp editor`.

---

## Rank Inheritance

Inheritance is an important feature for managing large permission structures, particularly when multiple groups share similar permissions or are a linear progression, such as the staff track.

Inheritance allows one group to inherit the permissions of another group. This prevents the same permissions from needing to be assigned individually to multiple groups.

For example, if Admin inherits from Moderator, anyone assigned the Admin group automatically receives all permissions assigned to Moderator.

Inheritance can also be chained together:

`Admin → Moderator → User`

In this example, Admin inherits permissions from both Moderator and User.

This keeps the permission structure organized and makes it much easier to maintain shared permissions across multiple groups.

### ERRSA MC Inheritance Structure

On ERRSA MC, the inheritance tree looks like this:

![errsa-luckperms-inheritance.png](../../assets/images/developer-training/errsa-luckperms-inheritance.png){ width="900" }

The inheritance structure is organized around the central `user` group, which acts as the foundation for most player roles.

The `default` group grants only the most basic permissions, such as `/discord`, `/rules`, and `/help`. This is intentional, as new players who have not completed registration should not have access to commands such as teleportation or player homes.

The `user` group builds upon the default group by providing the fundamental permissions that registered players need across the network, regardless of their current gamemode. This includes commands such as `/spawn`, `/servers`, and `/tpa`.

Other groups are inherited only within their appropriate environments or worlds:

- **Survival:** The Survival group provides permissions related to the survival environment, including the economy, land claiming, and other survival-specific features.
- **Creative:** The Creative group provides permissions related to the creative environment, such as plot claiming and item spawning.
- **Events:** The Events group is inherited only on the Events server. This allows its permissions to be customized for individual gamemodes and events without affecting the main server.

Using inheritance this way helps prevent potential exploits caused by granting inappropriate permissions in the wrong environment. For example, economy-related permissions should not be available in the Creative world.

As mentioned in the [Server Fundamentals · Module 1](../fundamentals/mod1.md#luckperms-tracks-roles){ data-preview }, the `premperm` group is also separated from the actual VIP group. This allows premium permissions to be granted independently of VIP status, such as providing perks to the ERRSA Executive Board and staff team.

Other inheritance chains follow their respective progression tracks, such as the staff hierarchy of `Moderator → Admin → Developer → Server Lead`, or the rank-progression hierarchy with its respective groups.

---

## Rank Contexts

In LuckPerms, contexts determine when a group's permissions apply.

Contexts allow permissions to be restricted to specific environments, such as a particular world or server. This makes it possible to give players different permissions depending on where they are currently playing.

For example, the User group inherits:

- The Events group within the `events` server.
- The Survival group within the main survival world, `world`, as well as `world_nether` and `world_the_end`.
- The Creative group within `plotworld`.

This ensures that players only receive environment-specific permissions where they are appropriate.

For example, the Survival group grants permissions related to selling items, creating shops, and interacting with the economy. These permissions could be exploited if they were also available in the Creative environment.

Contexts are also useful for temporary or specialized environments. Staff members helping with builds can receive additional creative or WorldEdit permissions in designated testing worlds, while event-specific permissions can be applied exclusively on the Events server.

---

## Rank Weight

Group weight is another important part of the LuckPerms configuration, particularly when players belong to multiple groups, which is common on ERRSA MC.

Weight is a numerical value assigned to a group. It helps determine which group's permission nodes take priority when a player inherits conflicting permission values. It also influences which metadata takes priority, such as a player's primary group, prefix, or suffix.

A higher weight gives a group higher priority when LuckPerms resolves conflicting permission nodes or determines which group's metadata should take precedence.

For example, `User` has a weight of `1`, while `Moderator` has a weight of `100`. If a player belongs to both groups, and they have conflicting values for the same permission, the higher-weight `Moderator` group takes priority. Its metadata will also generally take priority when determining the player's primary group and associated display information.

This is particularly useful on ERRSA MC because players can belong to multiple groups across different tracks. Weight helps ensure that higher-priority roles are represented appropriately and that their permission values take precedence when conflicts occur.

### ERRSA MC Weight Structure

Each set of ranks on ERRSA MC has its own range of weights:

| Track / Group    | Weight Range |
|------------------|-------------:|
| Main track       |          0–2 |
| Rank progression |        20–33 |
| Zenith           |           40 |
| ERRSA            |        50–55 |
| Staff            |      100–104 |
| Events           |          200 |

These ranges are deliberately separated so that groups on more important tracks can take priority over groups on less important tracks.

For example, a player's staff rank should take priority over their regular player rank when resolving conflicting permission values or displaying their primary group and associated metadata.

The Events group has the highest weight so that its permission values and metadata can take priority when players are participating in events, without requiring changes to the main server's role structure.

!!! warning "Permission conflicts"
    Although group weight helps resolve conflicting permission values, it should not be used as a substitute for understanding the permission inheritance structure.

    When troubleshooting a permission conflict, review the assigned groups, inherited permissions, contexts, and actual permission nodes. Also verify that the relevant groups have the intended weights and that the permission values are being applied in the correct contexts.

---

## Using the Editor

The online LuckPerms editor is the primary place to make permission changes and review the current configuration.

Its visual interface makes it easier to navigate groups, tracks, and permissions while reducing the likelihood of mistakes. A unique editor link can be generated in-game using `/lp editor`.

### Main Editor Page

When you first open the editor, you will be greeted with the following page:

![Mod7_LP_Main_Page.png](../../assets/images/developer-training/Mod7_LP_Main_Page.png)

The dropdown arrows on the left side allow you to expand and select individual tracks, groups, or users.

There are also two (+) buttons that allow you to create new tracks or groups.

In the top-right corner is the **Apply** or **Save** button. Whenever you make changes, you must click this button to apply and save the updated permission data in-game.

!!! warning "Generating a new editor link"
    After applying your changes, you **MUST** generate a new editor link in-game before making any additional edits.

    Continuing to use the previous editor session can result in changes being overwritten. As a best practice, after clicking the apply or save button, verify that the changes were saved in-game and immediately close the editor. Then generate a fresh link before making further modifications.

### Viewing a Group

Selecting a specific group will open its configuration page:

![Mod7_LP_Role.png](../../assets/images/developer-training/Mod7_LP_Role.png)

The top of the page displays information about the selected group, while the center contains its permissions and other configuration nodes.

In this example, the Developer group contains a permission, display name, inheritance, prefix, and weight.

These are common elements of a group, although not all are required. A group can exist with only permissions, inheritance, or other metadata depending on its purpose.

### Wildcard Permissions

The asterisk (`*`) is known as a wildcard. It acts as a placeholder that can represent multiple permission nodes.

For example:

- `essentials.kick` grants access to the kick command.
- `essentials.*` grants access to all matching Essentials permissions.
- `*` grants access to all permissions recognized by LuckPerms and the relevant plugins.

Wildcards are useful when granting large sets of related permissions without having to assign every individual node manually.

However, they should be used with extreme caution. A wildcard can grant access to far more functionality than intended, including administrative commands and permission bypasses.

!!! warning "Unintended behavior"
    Developers automatically receive all permissions because they are given the `*` wildcard. This includes permissions that bypass costs, cooldowns, and other gameplay restrictions.

    These permissions can cause unintended behavior when testing plugins or playing normally on the server. 
    Whenever possible, test plugins and investigate bugs using an alternate account, or temporarily remove your 
    Developer group to avoid unintentionally bypassing normal gameplay restrictions.

### Editing Permissions and Nodes

Adding or modifying permissions is done through the controls at the bottom of the editor:

![Mod7_LP_Edit.png](../../assets/images/developer-training/Mod7_LP_Edit.png)

The controls work as follows:

1. **Node Type:** The dropdown on the far left allows you to select what type of node you want to add. This is most commonly a permission, but can also be inheritance, weight, prefix, or other metadata.
2. **Value:** The next field specifies the value of the node. For example, when adding a permission, you might enter `essentials.kick`. Multiple values can be added by pressing 'Enter' and typing another value.
3. **Options:** This determines whether the node should be set to true or false. For permissions, this controls whether the permission is granted or denied.
4. **Contexts:** These fields allow you to specify where the node should apply, such as a particular world, server, or gamemode.
5. **Add:** The button on the far right adds the configured node to the group. Newly added nodes will appear in the main list, highlighted in green.

Once you have finished making changes, click **Apply** or **save** in the top-right corner to save and apply them to the server.

---

## Managing and Updating Permissions.

Permission changes are generally only made as part of new content development, or changes to the existing server structure, under the direction of the Server Lead.

Common examples include:

- **New worlds or gamemodes:** A new group may need to be created with appropriate contexts for the new environment.
- **Plugin configuration changes:** Changes to plugin functionality may require permissions to be added, removed, or modified. For example, changing the number of available player homes may require updating the associated permission.
- **Rank progression updates:** Expanding the rank progression system requires creating new groups and adding them to the appropriate track.
- **New plugins:** When a plugin is added, its permissions must be reviewed and assigned to the appropriate groups.

In general, changes to the permission structure should be made under the direction of the Server Lead, as they decided what new content is added, or existing content is changed on the server. There are a few exceptions to this rule:

- **Exploits and bugs:** If an issue is discovered because permissions are incorrectly configured, it should be addressed immediately. Server Lead approval is not required to correct an active exploit or prevent unintended access.
- **Events:** The Events group may need to be customized for individual events on the Events server. In most cases, the permissions inherited from the User group are sufficient, so additional permissions may not be necessary.

If you are ever unsure whether a permission change is appropriate, consult the Server Lead before proceeding.

With the exception of customizing the `Events` group for an upcoming event, all permission structure changes should also be documented in the Changelog. This process is covered in the next module.

---

<nav class="handbook-next" aria-label="Continue reading">
  <a href="../mod8/">
    <span class="handbook-next__copy"><small>Next section</small><strong>Module 8 · Documentation & Version Control</strong><span>Learn how the server handles documentation and version control.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>
</nav>