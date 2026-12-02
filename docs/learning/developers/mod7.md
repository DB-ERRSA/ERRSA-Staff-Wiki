---
tags:
  - DEV
  - SERVER LEAD
---

# Permission Management

Managing permissions is an important part of ERRSA MC. It allows different groups of individuals to have different levels of access on the server. This makes it easy for setting up different game enviorments such as the surival and creative world, where different commands are only appropriate in one environment. It also allows for separating staff permissions and commands from regular players, or unlocking access to new commands through player leveling systems.

___

## Luckperms Overview (network configuration)

ERRSA MC uses a plugin called [LuckPerms] for permission management. It features in-game commands for promotions, demotions, and editing, as well as a visual online interface for managing roles and permissions, accessible in-game through the `lp editor` command.

Because ERRSA MC is a network, LuckPerms connects through the proxy and communicates individually to each paper server. The data is stored in our SQL database which keeps it centralized for each of the paper servers. This means regardless of what server you join, your roles and permissions will come along with you.

There is one exception to this rule; the testing server. Because this environment is specifically for the dev team, or those working with the dev team, to test different plugins, config options, or bugs, LuckPerms was specifically seperated to allow for more permissions access for all staff without affecting the main servers permission structure.

---

## Roles & Permissions Overview

Roles and Permissions are the most important aspect of LuckPerms.
Permissions can be though of as a specific code that grants access to a specific command or feature. For example the `essentials.kick` permission gives access to the `/kick` command, while the `essentials.mute.exempt` permission prevents that player from getting muted.
Roles are a way to group permissions together into an easy to distribute package. For example, a `Moderator` role can contain permissions for all moderation related actions (kick, mute, ban, etc.) and rather than having to give a player each permission individually, the moderator role can be granted which comes packaged with all the set permissions.

Permissions don't have to be part of a role, they can also be applied directly to specific players. This can be helpful for giving a specific player access to a command, world, or tag. For example, the custom guild plugin we use applies LuckPerm tags directly to the player for their guild tag. This allows them to have their guild tag displayed in game next to their name, without creating hundreds of unnecessary "fake" roles with no additional permissions.

While the staff wiki does have permissions listed for each of the staff ranks in the [Staff Permissions Page](../../plugins/staff-permissions.md){ data-preview } as well as the specific plugin pages, these lists need to be updated manually and may be behind what is actually live on the server. For that reason, it's recommended to view the LuckPerms editor once you have access, as it displays the live server data for all ranks including non-staff roles. This can be accessed in-game using `/lp editor`.

---

## ERRSA MC Roles



---

## Tracks

---

## Inheritence & Weight

---