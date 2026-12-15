---
tags:
- DEV
- SERVER LEAD
---

# Module 2 · Plugin Management

Plugins are the foundation of many of ERRSA MC's systems. They allow us to extend Minecraft beyond its vanilla 
capabilities, introduce custom features, manage player permissions, and connect different parts of our network.

A large portion of a Developer's responsibilities involves working with plugins. However, managing plugins is not 
simply a matter of downloading a `.jar` file and uploading it to the server. Every change can potentially affect 
gameplay, server performance, existing features, or other plugins.

This module introduces how plugins function, how to evaluate changes, and how to manage them safely within ERRSA's infrastructure.

It is not intended to teach custom plugin development or advanced troubleshooting. 
See [Module 3 · Plugin Development](mod3.md){ data-preview } and [Module 5 · Troubleshooting](mod5.md){ data-preview } for those topics.

---

## Understanding Plugins

Plugins are software extensions that add functionality to a Minecraft server.

Most plugins used by ERRSA are written in Java. Before a plugin can be used on the server, its source code is compiled, 
meaning it is converted into instructions that a computer can execute.

The compiled code is then packaged into a `.jar` file, which can also contain configuration files, supporting code, 
and other resources needed by the plugin.

*[Java]: A programming language used to develop software.
*[Source code]: Instructions written by a programmer that define how a program behaves.
*[JAR]: A file format used to package Java programs and their associated resources.

Plugins may introduce entirely new features or modify existing Minecraft behavior.

For example:

| Plugin | Purpose |
| --- | --- |
| EssentialsX | Provides common server commands and utilities. |
| GriefPrevention | Protects player claims and helps prevent griefing. |
| LuckPerms | Manages groups and permission assignments. |
| Multiverse-Core | Allows multiple worlds to exist on a Paper server. |
| Geyser | Translates Bedrock protocol traffic for Java-based servers. |
| ERRSA-MC-Core | Provides custom functionality developed for ERRSA. |

Some plugins operate independently, while others depend on additional plugins, shared services, 
databases, or network communication.

Understanding these relationships is essential before making changes.

### Plugin Files and Data

A plugin will commonly involve several types of files.

| File or folder | Purpose |
| --- | --- |
| `plugins/PluginName.jar` | Contains the compiled plugin code. |
| `plugins/PluginName/config.yml` | Contains configurable settings, if provided. |
| `plugins/PluginName/` | May contain additional configuration, data, or generated files. |
| External database | May store information outside the server's file system. |

Example:

```text
plugins/
├── EssentialsX.jar
├── GriefPrevention.jar
├── LuckPerms-Bukkit.jar
│
├── Essentials/
│   ├── config.yml
│   └── userdata/
│
├── GriefPreventionData/
│   ├── config.yml
│   └── PlayerData/
│
└── LuckPerms/
    └── config.yml
```

This is an illustrative structure. Actual folder names and contents vary between plugins.

!!! warning "Plugin data is not always stored locally"
    Some ERRSA plugins communicate with external databases or services. Removing a plugin's `.jar` does not necessarily
    remove its stored information.

    Likewise, deleting a plugin's data folder may permanently remove information that cannot be easily recreated.

    Never delete plugin data without understanding its purpose and receiving the required approval.

---

## Evaluating Plugin Changes

One of the most important responsibilities of an ERRSA Developer is understanding **when a plugin should be added, 
modified, replaced, or removed**.

Not every suggestion requires a new plugin, and not every technical problem should be solved by modifying the server.

ERRSA aims to maintain a stable Minecraft experience while providing features that strengthen our community.

Every change should have an identifiable purpose.

### Is the Change Necessary?

Before proposing a change, ask yourself:

- What problem are we trying to solve?
- Is this an actual problem or simply a preference?
- How many players are affected?
- Does the change align with ERRSA's goals?
- Will it introduce unnecessary complexity?
- Could it interfere with existing systems?
- Is the expected benefit worth the potential risks?

For example, a player may suggest adding a plugin that introduces a completely new transportation system.

Although the feature may be convenient, it could reduce the usefulness of existing transportation methods or conflict 
with intentional gameplay decisions.

The purpose of this evaluation is not to reject new ideas. It is to ensure that proposed changes are considered carefully.

### Implementation Options

Once the problem is understood, research the possible solutions.

Common options include:

1. Adjusting an existing plugin's configuration.
2. Using an existing feature that players may not know about.
3. Updating an existing plugin to resolve a known issue.
4. Installing an existing third-party plugin.
5. Modifying an ERRSA-owned plugin.
6. Developing a new custom plugin.
7. Making no change if the benefits do not justify the risks.

!!! tip "Start with the existing system"
    Before installing or developing another plugin, determine whether the desired functionality can already be achieved
    through something installed on ERRSA.

    The simplest reliable solution is generally preferable to introducing additional software.

### Existing Plugins vs. Custom Development

When a new feature is necessary, ERRSA generally prefers evaluating existing plugins before developing one from scratch.

Existing plugins may offer several advantages:

- Features may already have undergone testing.
- Bugs and compatibility issues may already be documented.
- Development time is reduced.
- Updates and maintenance may be handled by the original developer.
- Existing documentation and community support may be available.

However, an existing plugin is not automatically the best solution.

It may introduce unnecessary features, create compatibility problems, conflict with our infrastructure, or become unsupported.

Custom development may be preferable when:

- No suitable existing solution is available.
- The feature requires ERRSA-specific behavior.
- Existing plugins introduce unacceptable limitations.
- The functionality must integrate closely with our existing systems.
- Maintaining a small custom implementation would be more practical.

Custom development also creates long-term responsibilities. ERRSA must maintain the code, address bugs, and evaluate 
compatibility during future server updates.

These responsibilities are introduced further in [Module 3 · Plugin Development](mod3.md){ data-preview }.

### Researching Plugins

When evaluating third-party plugins, developers should research more than the plugin's description.

Important considerations include:

| Consideration | What to consider |
| --- | --- |
| Source | Is the plugin distributed by a trustworthy developer or organization? |
| Compatibility | Does it support our server software and Minecraft version? |
| Dependencies | Does it require other plugins or services? |
| Maintenance | Is the plugin actively maintained or reasonably stable? |
| Documentation | Are installation and configuration instructions available? |
| Known issues | Are there unresolved bugs relevant to ERRSA? |
| Performance | Could the plugin introduce significant resource usage? |
| Data storage | Does it create files or require a database? |
| Security | Does it introduce unnecessary access or external connections? |

Common sources for plugin information include:

- [Modrinth](https://modrinth.com/plugins)
- [Hangar](https://hangar.papermc.io/)
- [SpigotMC Resources](https://www.spigotmc.org/resources/)
- [PaperMC Documentation](https://docs.papermc.io/)
- Official plugin documentation and source repositories.

!!! warning "Third-party software"
    Plugin `.jar` files contain executable code.

    Do not download plugins from random file-sharing websites or unverified sources. A malicious or compromised plugin 
    may affect the entire server, including its files and connected services.

    Plugins obtained from reputable sources should still be reviewed for compatibility and potential risks.

### Server Lead Approval

Developers do not independently determine the direction of the server.

The Server Lead is responsible for approving changes that affect ERRSA's infrastructure, gameplay, and player experience.

Before implementing a proposed change, communicate:

1. **The problem:** What is happening, and why does it matter?
2. **The proposed solution:** What specifically would change?
3. **Alternatives:** Are other solutions available?
4. **Risks:** What could break or behave differently?
5. **Implementation:** How would the change be tested and deployed?

Routine bug and exploit fixes within a Developer's assigned responsibilities may not require separate approval each time. 
However, consult the Server Lead before adding, removing, replacing, or substantially modifying production plugins, or 
whenever the scope of your authority is unclear.

---

## Plugin Compatibility

Selecting the correct plugin requires understanding three separate compatibility considerations:

1. Server software.
2. Minecraft version.
3. Java runtime version.

A plugin may satisfy one requirement while failing another.

### Server Software Compatibility

As explained in [Module 1 · Server Architecture](mod1.md){ data-preview }, ERRSA operates both Paper servers and a Velocity proxy server.

These platforms serve different purposes and use different plugin APIs.

**Paper servers**

Paper plugins are designed to operate on the Paper server.

Bukkit and Spigot are earlier Minecraft server projects that established much of the foundation upon which Paper was built. 
Because Paper builds upon these projects, it supports most plugins originally developed for Bukkit and Spigot, although 
compatibility is not guaranteed.

Paper is not the only software available for running Minecraft servers. Other options, such as Fabric, Forge, NeoForge, 
and Quilt, offer their own advantages and disadvantages and support different methods of extending Minecraft's functionality.

| Plugin platform | Paper compatibility |
| --- | --- |
| Paper | Intended platform |
| Bukkit / Spigot | Often compatible; verify individually |
| Velocity | Not directly compatible |
| Fabric / Forge / NeoForge / Quilt | Not directly compatible |

**Velocity proxy**

Velocity requires plugins specifically developed to operate with its proxy API.

| Plugin platform | Velocity compatibility |
| --- | --- |
| Velocity | Intended platform |
| Paper / Bukkit / Spigot | Not directly compatible |
| Fabric / Forge / NeoForge / Quilt | Not directly compatible |

!!! warning "Know where a plugin belongs"
    For example, a plugin designed to manage player connections at the proxy cannot necessarily be installed on a Paper server.

    Similarly, a plugin that modifies world blocks or inventories will normally need to be installed on the relevant Paper server rather than the proxy.

Before downloading anything, identify which part of ERRSA's infrastructure requires the functionality.

### Minecraft Version Compatibility

When new Minecraft versions are released, the game’s internal systems, APIs, behavior, or file structures may change.

As a result, plugins may require updates to remain compatible.

However, plugins are not automatically incompatible simply because their advertised Minecraft version differs from the server version.

Some plugins support multiple Minecraft versions, while others rely on version-specific functionality.

For example, if ERRSA MC were running Paper 1.21.4:

A plugin advertised for Minecraft 1.21.4 is a reasonable candidate, but its compatibility should still be verified.

A plugin advertised for another version requires further research or testing rather than automatically being considered functional or broken.

When evaluating compatibility:

1. Check the plugin's supported Minecraft versions.
2. Read its release notes and documentation.
3. Determine whether the installed server version is explicitly supported or requires additional compatibility testing.
4. Review known incompatibilities.
5. Test functionality on the `Testing` Server and review console logs for warnings or errors before deploying to live servers.

### Java Runtime Compatibility

Minecraft Java Edition servers and many plugins require a Java runtime, the software that executes compiled Java code.

Java runtime versions are separate from Minecraft versions.

For example, Paper 1.21.4 commonly runs on Java 21.

A plugin compiled for a newer Java runtime may fail to load on an older runtime.

For instance:

| Plugin requirement | Server runtime | Expected result |
| --- | --- | --- |
| Java 21 | Java 21 | Runtime requirement satisfied |
| Java 17 | Java 21 | Generally compatible at the runtime level |
| Java 25 | Java 21 | Cannot normally load classes requiring Java 25 |

Meeting the Java requirement does not guarantee that the plugin is compatible with the Minecraft version or server platform.

!!! info "Minecraft and Java versions are separate"
    Updating Minecraft does not automatically mean the Java programming language has changed.

    Always verify the Java runtime requirements of the server software and plugin independently.

### Multi-Version Support

As explained in [Module 1 · Server Architecture](mod1.md#minecraft-versions-player-compatibility){ data-preview }, 
ViaVersion translates packets from newer clients into a format the server understands. It does not change the server 
version or add newer gameplay content.

These tools help clients communicate with the server, but they do not automatically make outdated plugins compatible with newer server software.

For example:

> A player running a newer Minecraft client may successfully connect through ViaVersion.
>
> However, a plugin installed on Paper must still be compatible with the server software and its underlying Minecraft version.

---

## Plugin Conflicts

Even when plugins meet their compatibility requirements, they may interfere with one another.

A plugin conflict occurs when two or more plugins interact in a way that causes unexpected or undesirable behavior.

Conflicts are not always obvious.

A server may start successfully while certain commands, events, or gameplay features fail to behave correctly.

### Common Types of Conflicts

| Conflict | Example |
| --- | --- |
| Command conflicts | Two plugins register the same command. |
| Event conflicts | Multiple plugins modify or cancel the same player interaction. |
| Gameplay conflicts | Two plugins attempt to control the same mechanic. |
| Permission conflicts | Different systems affect who can perform an action. |
| Data conflicts | Plugins interact incorrectly with shared information. |
| Performance issues | Heavy workloads create delays that affect other systems. |

### Example: PvP and Container Interactions

Suppose ERRSA wants to allow players to open containers during PvP combat.

However, [GriefPrevention](../../plugins/permissions-and-moderation/griefprevention.md){ data-preview } provides combat 
restrictions designed to discourage players from escaping or protecting items during combat.

A Developer should determine:

- Which plugin is blocking the interaction?
- Does the plugin offer a setting to change this behavior?
- Is the behavior intentionally part of the combat system?
- Could changing it introduce new exploits?
- Would another plugin conflict with the existing protection system?

Installing another plugin that attempts to override the restriction may introduce additional problems rather than resolve the original issue.

The correct approach is to understand the interaction before selecting a solution.

### Researching Conflicts

A basic troubleshooting process may involve:

1. Identifying the affected feature.
2. Determining which plugins interact with that feature.
3. Reviewing their configuration and documentation.
4. Checking available error messages and logs.
5. Reproducing the issue in a controlled testing environment.
6. Testing one proposed change at a time.
7. Recording the results.

!!! tip "Do not assume the most recent plugin is responsible"
    An issue appearing after an update may involve multiple plugins, configuration changes, or previously unnoticed behavior.

     Review the evidence before assigning a cause.

Advanced troubleshooting methods are covered in [Module 5 · Troubleshooting](mod5.md){ data-preview }.

---

## Plugin Dependencies

Plugins can rely on other plugins, libraries, or services to provide functionality.

These relationships are called dependencies.

Before installing, updating, replacing, or removing a plugin, developers must understand what depends on it.

### Hard Dependencies

A hard dependency is another plugin that must be available for the dependent plugin to load correctly.

If a required dependency is missing or incompatible, the dependent plugin may fail to enable.

For example:

> Plugin A requires Plugin B to provide a necessary service.
>
> If Plugin B is removed, Plugin A cannot operate correctly.

Hard dependencies are commonly declared in plugin metadata.

### Soft Dependencies

A soft dependency is an optional plugin integration.

The dependent plugin may still function without it, but certain features or integrations may become unavailable.

For example:

> Plugin A can operate independently.
>
> When Plugin B is installed, Plugin A enables an additional integration.

Not every optional integration is formally declared as a soft dependency.

Always consult the plugin documentation and metadata to understand its actual requirements.

### Example: QuickShop and the Economy

ERRSA's economy involves several interconnected systems.

[QuickShop-Hikari](../../plugins/gameplay-and-progression/quickshop-hikari.md){ data-preview } uses 
[Vault](../../plugins/server-and-infrastructure/vault.md){ data-preview } to communicate with the server’s economy
provider. Vault provides an API that allows economy-related plugins to access a common economy system.

Vault acts as an intermediary between plugins and supported economy systems.

Conceptually:

```text
QuickShop
    |
    v
  Vault
    |
    v
Economy Provider
```

If an essential component of this integration is unavailable, shop transactions may stop functioning correctly.

QuickShop-Hikari lists [ProtocolLib](../../plugins/server-and-infrastructure/protocollib.md){ data-preview } as a soft dependency. 
Removing ProtocolLib will still allow shops to function but at the cost of losing display items.

However, the exact hard and soft dependencies depend on the installed plugin version and configuration.

Do not assume that every plugin in an integration is a declared hard dependency.

### Cross-Server Dependencies

Some ERRSA systems operate across multiple server instances.

For example, a network feature might involve:

- A Velocity plugin.
- A corresponding Paper plugin.
- A shared database.
- Communication between these components.

A plugin may appear to load successfully while its connection to another component is unavailable.

This means a plugin's dependency requirements may extend beyond other `.jar` files.

For example, [EventBridge](../../plugins/server-and-infrastructure/eventbridge.md){ data-preview } operates across 
Velocity and Paper to manage events throughout the ERRSA MC Network.

The Velocity component manages player access and transfers between servers, while the Paper component manages event 
functionality within the Minecraft server itself.

These components communicate with each other, allowing staff to manage events across multiple servers rather than being 
limited to a single server.

!!! warning "Dependencies affect removal"
    Removing a plugin without checking its dependencies can break unrelated features.

    Before removing or replacing a plugin, identify the systems that depend on it and determine how they will be affected.

---

## Plugin Configuration

Many plugins provide configuration files that allow developers to change behavior and settings without modifying Java code.

Common configuration file formats include:

- YAML (`.yml` or `.yaml`)
- JSON (`.json`)
- TOML (`.toml`)
- Properties (`.properties`)

The available format depends on the plugin, but are all modified similarly.

### Understanding YAML

YAML is commonly used for Minecraft plugin configuration.

Consider the following example:

```yaml
features:
  enabled: true
  cooldown-seconds: 30

messages:
  welcome: "Welcome to ERRSA!"

blocked-worlds:
  - Lobby
  - PlotWorld
```

This configuration includes several common elements.

| Element | Explanation |
| --- | --- |
| `features:` | A section containing related settings. |
| `enabled: true` | A Boolean value enabling a feature. |
| `cooldown-seconds: 30` | A numeric setting. |
| `welcome:` | A text setting. |
| `blocked-worlds:` | A list of values. |

YAML relies on indentation to organize information.

Incorrect indentation or formatting may cause a plugin to reject its configuration or interpret it incorrectly.

For example:

```yaml
features:
  enabled: true
  cooldown-seconds: 30
```

is not structured the same as:

```yaml
features:
enabled: true
cooldown-seconds: 30
```

The second example does not correctly nest the values under `features`.

### Editing Configurations

Before modifying a configuration:

1. Confirm which plugin and server instance the file belongs to.
2. Review the plugin documentation.
3. Understand what the setting controls.
4. Determine whether other systems depend on the behavior.
5. Obtain approval when required.
6. Back up the original configuration.
7. Make the change in an appropriate environment.
8. Validate the configuration and test the result.
9. Document relevant changes in the [Server Changelog](../../changelog/releases.md){ data-preview }, as discussed in [Module 8 · Documentation & Version Control](mod8.md){ data-preview }.

Some plugins support configuration reload commands, while others require a restart.

Do not assume that a reload command safely applies every setting.

When the plugin's documentation requires a restart, follow that requirement.

### Configuration Limitations

Not every plugin feature can be modified through configuration.

Some behavior is implemented directly in the plugin's code.

For example, a plugin may allow developers to adjust the duration of a combat timer without allowing them to 
change every restriction associated with that timer.

If the required setting does not exist, possible solutions include:

- Using an alternative supported feature.
- Requesting a change from the plugin developer.
- Evaluating a maintained alternative or fork (a separate copy of a project developed independently).
- Modifying an ERRSA-owned plugin where appropriate.
- Developing another solution with approval.

Adding an arbitrary setting will not create new functionality unless the plugin is programmed to recognize it.

### Configuration Changes During Updates

Plugin updates may introduce, rename, or remove settings in their config files.

Do not assume plugins automatically insert newly introduced options into an existing configuration file. You may need to 
regenerate a default configuration in the Testing Server or a local environment, compare it with the original, and merge new options without losing ERRSA-specific settings.

Developers should compare release notes, default configurations, and migration instructions when updating.

!!! warning "Do not blindly replace existing configurations"
    Replacing an existing configuration with a newly generated default file can erase ERRSA-specific settings.

    Preserve the original, review differences, and migrate settings carefully.

### Plugin Data vs. Configuration

Configuration files control behavior.

Data files store information created or maintained while the plugin operates.

Examples may include:

- Player information.
- Claim information.
- Saved locations.
- Economy records.
- Plugin-generated databases.

Although both may exist inside a plugin's folder, they serve different purposes.

Developers must distinguish settings from persistent data before editing or deleting files.

---

## Plugin Permissions

Many plugins restrict functionality through permission nodes.

Permission nodes are identifiers used to determine whether a player or group can perform an action.

For example, a plugin may define permission nodes for:

- Accessing a command.
- Using an administrative feature.
- Bypassing a cooldown.
- Managing another player's information.
- Modifying protected areas.

Permissions and their management are discussed further in [Module 7 · Permission Management](mod7.md){ data-preview }.

---

## Plugin Lifecycle Management

Plugin management includes more than installation.

A Developer may be responsible for installing, updating, replacing, configuring, or removing plugins during their time with ERRSA.

Each operation introduces different risks.

### Installing Plugins

Before installing a plugin:

1. Confirm the feature is necessary and approved.
2. Research available solutions.
3. Verify the intended server platform.
4. Verify Minecraft and Java runtime compatibility.
5. Identify dependencies and possible conflicts.
6. Obtain the plugin from a trusted source.
7. Identify any existing data or functionality that could be affected.
8. Prepare a testing and rollback plan.

Once the necessary checks are complete, the installation can be tested.

A typical installation on a Paper server involves:

1. Stopping the appropriate testing server.
2. Uploading the compatible `.jar` to its `plugins/` directory.
3. Installing any required dependencies.
4. Starting the server.
5. Checking the startup logs.
6. Reviewing generated configuration files.
7. Configuring and restarting as required.
8. Testing the intended functionality.

Velocity plugins follow a similar general process but must use compatible Velocity builds and their own documentation.

!!! info "One server does not represent the whole network"
    Installing a plugin on the Primary backend does not automatically install it on Events, Testing, or Velocity.

    Confirm exactly where each component needs to operate.

### Updating Plugins

Plugin updates may introduce:

- Bug fixes.
- Security improvements.
- New features.
- Compatibility updates.
- Configuration changes.
- Changes to stored data.
- Removed or modified functionality.

An update is not automatically risk-free simply because it is newer.

Before updating:

1. Review the changelog.
2. Identify any breaking changes.
3. Check server and dependency compatibility.
4. Determine whether configuration or data migration is required.
5. Prepare backups.
6. Test the new version.
7. Obtain the necessary approval for deployment.

For a typical approved `.jar` replacement:

1. Stop the affected server.
2. Confirm the necessary backups are available.
3. Remove or archive the previous plugin `.jar`.
4. Upload the replacement `.jar`.
5. Preserve existing data and configurations unless migration instructions require changes.
6. Start the server and review its logs.
7. Complete any required configuration migration.
8. Restart again if necessary.
9. Verify the plugin and its integrations.

!!! warning "Avoid conflicting plugin files"
    Do not leave multiple versions of the same plugin in the `plugins/` directory. Preserve original data files in a 
    separate backup and follow migration instructions rather than mixing incompatible data versions.

### Removing or Replacing Plugins

Removing a plugin may affect more than its own functionality.

Before removing one, determine:

- Whether other plugins depend on it.
- Whether it provides an essential server service.
- Whether players rely on its stored information.
- Whether its configuration or data should be preserved.
- Whether removing it changes permissions or protections.
- Whether an alternative plugin will replace it.

A plugin's `.jar` can generally be removed while the server is stopped, but its stored data should not automatically be deleted.

If replacing a plugin, review whether the replacement supports migration from the previous system.

!!! warning "Replacing plugins does not guarantee data compatibility"
    Two plugins providing similar features may use entirely different data formats.

    For example, replacing a claim-protection plugin does not automatically transfer existing claims.

    Data migration must be assessed separately.

---

## Backups and Rollback

Backups allow developers to recover data from unexpected problems.

A rollback plan defines how a change can be reversed if testing or deployment fails.

Both should be considered before making significant modifications.

### What Should Be Backed Up?

The required backup depends on the affected system.

| Change | Potential backup requirements |
| --- | --- |
| Configuration edit | Original configuration file |
| Plugin update | Previous `.jar`, configuration, and plugin data |
| Plugin replacement | Existing plugin files, data, and related integrations |
| Database change | Relevant database backup or export |
| Major infrastructure change | All affected files, worlds, configurations, and external data |

ERRSA uses Apex Hosting to manage its server infrastructure.

Apex panel backups are saved copies created through the hosting control panel, typically focused on world data. Check 
their contents before relying on them; manually downloaded plugin files and database exports may also be needed.

A backup of a server's files may not include external databases or services.

When the full impact of a change is uncertain, back up all potentially affected files and data, not just the files you expect to edit.

### Using FTP Safely

FTP-based file management tools can be useful for transferring large numbers of files or creating local backups.

However, file management mistakes can damage a server's directory structure.

Developers should:

- Confirm the correct server and directory.
- Avoid unintentionally moving or renaming folders.
- Verify upload and download destinations.
- Preserve the existing file structure.
- Use a dedicated FTP client, such as [FileZilla](https://filezilla-project.org/), over Apex's browser-based file manager, 
particularly when transferring or moving multiple files and folders.
- Check that downloaded backups are complete.

!!! warning "Verify file operations"
    Apex's browser-based file manager can make it easy to unintentionally move files or folders into other directories, 
    particularly when using drag-and-drop with expanded folders.

    Accidentally altering the server's file structure may prevent plugins or the server itself from functioning correctly.

    For this reason, Developers are encouraged to use a dedicated FTP client, such as FileZilla, which provides greater 
    visibility and control over file transfers and their destinations.

    Regardless of the tool used, verify that files and folders are in their intended locations before restarting the server.

### Rollback Planning

Before deploying a change, ask:

> If this fails, can we safely return the server to its previous state?

For a simple plugin update, rollback may involve restoring the earlier `.jar` and its configuration.

However, some plugin updates modify stored data or database schemas.

In those situations, simply restoring the old `.jar` may not be sufficient.

A rollback plan must account for any data migration or irreversible changes.

!!! danger "Backups must be usable"
    A backup is only useful if it contains the information needed for recovery.

    Verify backup coverage, integrity, and access before relying on it.

---

## Using the Testing Server

ERRSA maintains a separate `Testing` Server to test changes before introducing them to the `Primary` Server.

As explained in [Module 1 · Server Architecture](mod1.md){ data-preview }, the Testing server is intended to provide a controlled environment for evaluating changes.

Testing is especially important because ERRSA operates multiple interconnected systems.

### What Should Be Tested?

Depending on the change, developers should verify:

- The server starts successfully.
- The plugin loads without relevant console errors.
- Required commands and features operate correctly.
- Configuration settings behave as intended.
- Permissions are applied correctly.
- Existing systems continue to function.
- Dependencies and integrations remain available.
- No unexpected data changes occur.

### Maintaining an Accurate Test Environment

Testing is most useful when the test environment reasonably represents the affected production system.

Important considerations include:

- Server software version.
- Installed plugin versions.
- Configuration differences.
- World or test data.
- External integrations.
- Permission behavior.

However, the Testing server must remain appropriately isolated from production.

!!! danger "Testing isolation"
    A test environment should not unintentionally modify live player data, production databases, or external services.

    Before testing plugins that communicate with SQL, Velocity, Discord, or other integrations, verify which systems they are connected to.

    Never assume that copying a production configuration automatically makes it safe for testing.

### Documenting Test Results

A developer should be able to explain:

1. What was changed.
2. Why the change was necessary.
3. What functionality was tested.
4. Whether the test succeeded.
5. Whether unexpected behavior occurred.
6. Whether the change is ready for review or deployment.

For example:

> **Change:** Updated a plugin to resolve an interaction issue.
>
> **Environment:** `Testing` Server.
>
> **Results:** Plugin loaded successfully, intended functionality worked, and related features showed no issues during the tests performed.
>
> **Remaining concerns:** Additional testing of specific edge cases may be necessary.
>
> **Status:** Ready for Server Lead review.

Testing does not guarantee that every possible issue has been discovered, but it significantly reduces the risks associated with changes.

---

## Example: Evaluating a Plugin Request

Consider the following scenario:

> Players suggest adding gravestones so that their items remain recoverable after death.

A Developer should not immediately download and install the first gravestone plugin they find.

Instead, follow the evaluation process.

### Step 1: Understand the Request

Determine what players are trying to achieve.

Are they primarily concerned about finding their death location, recovering items before despawn, or preventing permanent item loss?

These problems may have different solutions.

### Step 2: Evaluate Gameplay Impact

Consider whether the feature would change existing survival mechanics.

For example, indefinite item protection could significantly reduce the consequences of dying.

Possible alternatives might include:

- Providing death coordinates.
- Extending the recovery opportunity.
- Introducing temporary gravestones.
- Limiting the number of unclaimed gravestones.

The appropriate solution depends on ERRSA's gameplay goals.

### Step 3: Identify Risks

Potential concerns include:

- Conflicts with existing item protection.
- Changes to PvP rewards.
- Persistent item storage.
- Unexpected item duplication or loss.
- Additional data storage.
- Plugin maintenance and compatibility.

### Step 4: Discuss the Proposal with the Server Lead

Discuss the request, gameplay impact, and risks with the Server Lead before researching implementation options. 
Proceed only if the Server Lead agrees the proposal is worth exploring.

### Step 5: Research Implementation Options

Explain the available options, expected benefits, and potential risks to the Server Leads.

Only proceed with the approved solution.

!!! tip "Think beyond whether something works"
    A Developer's responsibility is not limited to making software function.

    Developers should understand how technical decisions affect ERRSA's gameplay, infrastructure, maintainability, and community.

---

## Key Takeaways

Plugin management is a core responsibility of ERRSA Developers.

The most important principles from this module are:

1. **Understand the problem before selecting a solution.** Not every issue requires another plugin.
2. **Evaluate compatibility and dependencies.** A compatible `.jar` may still conflict with other systems.
3. **Protect existing functionality and data.** Configuration changes and plugin replacements can affect more than the intended feature.
4. **Research and test before deployment.** Production servers should not be used for unnecessary experimentation.
5. **Respect approval requirements.** Access to a system does not automatically authorize modifications.
6. **Plan for failure.** Maintain appropriate backups and understand how changes can be reversed.
7. **Document important changes.** Future developers should be able to understand what was modified and why.

The goal is not simply to add more functionality to ERRSA. It is to maintain a reliable, manageable, and enjoyable Minecraft experience.

---

<nav class="handbook-next" aria-label="Continue reading">
  <a href="../mod3/">
    <span class="handbook-next__copy"><small>Next section</small><strong>Module 3 · Plugin Development</strong><span>Learn about ERRSA-owned plugins and the development process.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>
</nav>
