---
tags:
- DEV
- SERVER LEAD
---

# Module 1 · Server Architecture

Players experience ERRSA MC as one Minecraft server, but behind the scenes it is a network of several servers, plugins,
and connected services. Developers need to know where each system runs, how the systems interact, and what a change 
might affect before working on them.

This module introduces that architecture and provides a practical tour of Apex Hosting, the control panel Developers 
will use regularly. It is not a guide to installing plugins, modifying databases, or fixing every error. Those skills 
are covered in later modules.

By the end, you should be able to:

- Identify the proxy and three Paper servers, and explain what each one does.
- Find the major Apex controls and distinguish the controls that provide information vs those that will make production changes
- Recognize the difference between a server, a world, a plugin, and a shared service.
- Explain where Java and Bedrock connections enter the network.
- Identify which systems a change or failure could affect, and when approval is required.

---

## The ERRSA MC Network

ERRSA uses four hosted server instances: one Velocity proxy server and three Paper servers. A server instance is a separately
managed running service with its own configuration, files, and console. Multiple Minecraft worlds can exist inside one Paper server.

![Velocity Proxy Example](../../assets/images/developer-training/Velocity_Proxy.png){ width="320" }

| Server | Software | Main purpose                                                                                                  |
| --- | --- |---------------------------------------------------------------------------------------------------------------|
| **Proxy** | Velocity | Receives player connections and routes them to the specified Paper server.                                    |
| **`Primary`** | Paper | Hosts the main Survival experience and other worlds, including Creative and Legacy Lake.                      |
| **`Events`** | Paper | Hosts activities and events separately from `Primary`.                                                          |
| **`Testing`** | Paper | Mirror of the `Primary` Server providing a controlled place to test changes and investigate technical problems. |

Follow a player's connection: 

> 1. A Java player connects to the ERRSA address
> 2. reaches Velocity
> 3. sent to the 
appropriate Paper server. 
>
> If the player later moves from `Primary` to `Events`, Velocity handles the transfer. 
> 
> If the player in `Primary` moves from Survival world to Creative world Velocity doesn't handle the transfer because the player is staying
> within the same server.

---

## Apex Hosting

[Apex Hosting](../../tools/apex-hosting/index.md){ data-preview } provides the hosting infrastructure and management 
panels used for ERRSA MC. Rather than requiring the ERRSA MC Committee to purchase, maintain, and troubleshoot physical 
hardware, Apex provides hosted servers, network connectivity, technical support, and tools for managing server processes, files, backups, and resource usage.

### The Network Dashboard

![Dashboard example](../../assets/images/developer-training/Server_Control_Panel.png) { width="320" }

The dashboard lists the servers your Apex account can access. Select the correct server before taking any action. 
Issuing a console command, uploading a file, restarting a server, or changing a scheduled task acts on the selected server. 
A command or plugin that communicates with other servers or shared services can still have network-wide effects.

The `Primary` Server has a larger resource allocation because it supports most player activity. Its New York location is 
associated with its Apex hosting package, while the other servers are hosted in Miami to reduce latency for the community. 
Packages and locations may change.

### Understanding the Server Panel

Selecting a server opens its dedicated control panel. Its main screen provides a status overview, common controls, 
and server settings.

![Server panel Example](../../assets/images/developer-training/Server_Panel.png){ width="320" }

| Panel item | What it means                                                                                                      |
| --- |--------------------------------------------------------------------------------------------------------------------|
| **Start / Stop / Restart** | Controls the selected server's process.                                                                            |
| **Force Stop** | Terminates an unresponsive process without waiting for a normal shutdown.                                          |
| **Server Location** | The hosting region for that instance.                                                                              |
| **Name** | The label used to identify the instance in Apex.                                                                   |
| **Player Slots** | The maximum number of players permitted to join, not the measurement of how many players the hardware can support. |
| **IP Address:Port** | The network endpoint of the selected instance.                                                                     |
| **Memory** | The memory allocated to the server, not its current usage.                                                         |
| **World** | The configured default world name.                                                                                 |
| **Game File** | The server software and version.                                                                                   |

!!! danger "Not everyday settings"
    Do not change the server location, IP/port, default world, game file, or advanced startup settings without explicit 
    approval from the Server Lead. Some are normally changed only when setting up, migrating, or resetting a server. 
    A wrong change can prevent players from joining, corrupt current files, or make a server start with unexpected files.

### Server Management

![Server Management options](../../assets/images/developer-training/apex-management.png){ width="320" }

This area contains the tools for observing the server and managing approved access. We will break down each tab
on the tool bar starting first with the "Server Management" tab.

| Option | Purpose |
| --- | --- |
| **Console** | Shows live startup messages, commands, warnings, and errors. Authorized staff can also send commands directly. |
| **Chat** | Displays player chat information available to the panel. |
| **Player History** | Helps identify connections and attempted connections to the selected instance. |
| **Panel Users** | Controls or displays which people have panel access and their assigned permissions. |
| **Audit** | Shows recorded panel activity, helping staff review who performed actions and when. |


#### Server Console

![Console Example](../../assets/images/developer-training/Server_Console.png)

The console displays a live record of events reported by the server, including startup messages, plugin activity, commands, 
warnings, and errors. Not every player action is logged. Previous logs can be downloaded from the `logs/` directory for later reference.

The red box in the screenshot highlights the command input field. A console command is an instruction sent directly to 
the server, rather than through a player's in-game chat. Console commands often run with elevated authority, so use them carefully. 
Resource graphs below the console show CPU and memory usage; they can indicate unusual activity but do not identify its cause on their own.

!!! warning "Console and audit data may be sensitive"
    Logs, command output, and panel records can expose player information or internal infrastructure. 
    Do not post them in public channels. Use approved staff communication and redact credentials or private information.

### Server Configuration:

![Server Configuration options](../../assets/images/developer-training/apex-configuration.png){ width="320" }

| Option | Purpose                                                                                                                                                                                     |
| --- |---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Config Files** | Gives access to selected settings and files through the server (all of which will also be found in File Management)                                                                         |
| **Customizations** | Provides options for startup parameters and other hosting or gameplay settings (i.e. auto plugin installers).                                                                               |
| **Scheduled Tasks** | Runs configured commands or maintenance actions automatically at specified times or intervals (i.e. issuing daily server restart, restart message warning, and backup files during restart) |
| **Server Profile** | Displays server profile settings and management options for the selected server.                                                                                                            |

Scheduled Tasks can automate operations such as restarts or recurring commands. Check the current task list before 
relying on an existing schedule. Creating or modifying a recurring task requires Server Lead approval because it can repeat 
changes without a Developer present.

### File Management & Backups

![File Management & Backups options](../../assets/images/developer-training/apex-files.png){ width="320" }

Most changes Developers make involve editing, modifying, moving, and deleting server files (i.e. configuration files, plugin `.jar` files, logs, and other server files).
This section is especially important because mistakes here can
affect live worlds, plugin data, or the server's ability to start.

| Option | Purpose |
| --- | --- |
| **Backups** | Create or restore saved copies of server data. |
| **FTP File Access** | Browse, edit, upload, or download files on the selected server. |

FTP (File Transfer Protocol) is a method of transferring files between computers and servers. Apex's FTP File Access area provides 
access to server files through a browser; a desktop file-transfer client can also be used for larger transfers. Unlike a backup, which is 
a saved copy for recovery, file access lets you work with the actual server files. See [Module 2 · Plugin Management](mod2.md){ data-preview } for safe file transfers.

Each Paper server and the Velocity proxy server has its own files, settings, configurations, and plugins. Changing a 
file on one server does not change files on another. Paper and Velocity plugins are not interchangeable.

Routine Apex backups are world-focused, so do not assume they contain every plugin file or external database. ERRSA has 
previously needed Apex support to recover additional files, but recovery is not guaranteed.

!!! danger "Production files and backups"
    Deleting files or restoring a backup can permanently remove newer data. Verify what the backup contains, preserve 
    affected files, and test changes on the `Testing` Server before coordinating deployment with the Server Lead.

### Network & Databases

![Network & Databases options](../../assets/images/developer-training/apex-network.png){ width="320" }

| Option | Purpose |
| --- | --- |
| **Additional Ports** | Allows additional network ports to be allocated to the server. Certain plugins, such as [Simple Voice Chat](../../plugins/display-and-media/voicechat.md){ data-preview }, require a separate port to communicate with players or external services. |
| **MySQL Database** | Provides access to MySQL databases and their connection information. Databases allow plugins and external services to store, retrieve, and share information outside of the server's local files. |
| **Subdomains** | Allows a readable server address to be configured instead of requiring players to enter an IP address and port. ERRSA MC uses `errsa.mc.gg` for the Velocity Proxy Server, which serves as the entry point for the entire network. |

A database is not necessarily exclusive to the server through which it was created. Multiple servers and external services can connect to the same database, allowing information such as player permissions and progression to be shared across the network.

Developers should be aware of which systems are connected to a database before modifying or deleting its contents.

Databases, SQL, and database management through [phpMyAdmin](../../tools/phpmyadmin/index.md){ data-preview } will be discussed further in [Module 4 · External Tools & Integrations](mod4.md){ data-preview }.

### Support & Monetization

![Support & Monetization options](../../assets/images/developer-training/apex-support.png){ width="320" }

| Option | Purpose |
| --- | --- |
| **Contact Support** | Allows staff to contact Apex Hosting for assistance with hosting-related issues, server infrastructure, and file recovery. |
| **My Service** | Provides access to information and management options related to the server's hosting package. |
| **Monetize Your Server** | Provides access to resources and services related to generating revenue from a Minecraft server. |

Developers may need to contact Apex Support when an issue cannot be resolved internally, such as a hosting outage or the recovery of server files that are no longer accessible.

Support requests should be coordinated with the Server Lead. Hosting package changes, billing, and monetization are not Developer responsibilities.

### Control Panel Responsibilities

Apex access allows Developers to view server status and logs, manage files, and operate the servers. Access does not grant 
unrestricted permission to make changes. Confirm the server and intended impact before using a control. Coordinate disruptive 
actions, production plugin changes, and restores with the Server Lead. Protect private information in logs and maintain records of changes.
 
---

## Velocity: The Network's Entry Point

## Velocity: The Network's Entry Point

[Velocity](https://papermc.io/software/velocity) is proxy software that connects multiple Minecraft servers into a single network. Both Velocity and Paper are maintained by [PaperMC](https://papermc.io/), the organization responsible for developing both software projects.

When a player connects to ERRSA MC using `errsa.mc.gg`, they first connect to the Velocity Proxy Server. Velocity then directs the player to the appropriate Paper Server and manages their connection as they travel between servers.

For example:

> A player connects to ERRSA MC and joins the `Primary` Server. Later, they use the server menu to join the `Events` Server.
>
> Velocity manages this transfer without requiring the player to disconnect and manually enter another server address.

Unlike a Paper Server, Velocity does not load Minecraft worlds, manage entities, or directly handle gameplay. Its primary responsibility is managing player connections and communication across the network.

### Player Information Forwarding

When Velocity connects a player to a Paper Server, it forwards information about that player, such as their identity and connection information.

A **forwarding secret** is a private value shared between the Velocity Proxy Server and its Paper Servers. It allows the Paper Servers 
to verify that forwarded player information originated from the trusted proxy.

This works alongside network protections to prevent unauthorized direct connections to the Paper Servers.

!!! warning "Forwarding secrets"
    Forwarding secrets are sensitive credentials and must not be shared publicly, included in documentation, or committed to GitHub.

### Typical Velocity Files

The Velocity Proxy Server has its own files, configurations, plugins, and logs, separate from those of the Paper Servers.

A typical Velocity file structure may look like this:

```text
velocity/
├── velocity.toml
├── forwarding.secret
├── velocity.jar
├── plugins/
│   ├── ExamplePlugin.jar
│   └── ExamplePlugin/
│       └── config.yml
└── logs/
    └── latest.log
```

| Item | Purpose |
| --- | --- |
| `velocity.toml` | The main Velocity configuration file. Defines the Paper Servers that Velocity can connect players to, connection settings, and other proxy behavior. |
| `forwarding.secret` | Contains the private value used to authenticate player information forwarded to Paper Servers. |
| `velocity.jar` | Contains the Velocity software itself and is used to start the proxy server. The actual filename may vary. |
| `plugins/` | Contains installed Velocity plugins and their associated configuration and data files. |
| `logs/` | Contains records of proxy activity, including player connections, server transfers, plugin messages, warnings, and errors. |

The example above illustrates a typical file structure. Actual filenames and plugin directories may differ.

!!! tip "Why the proxy matters during an outage"
    If players can connect to the `Primary` Server but cannot transfer to the `Events` Server, the Velocity Proxy Server 
    is still accepting player connections. The issue may instead be related to the `Events` Server or Velocity's connection to it.

    If players cannot connect to any server, the Velocity Proxy Server or another shared network component may be experiencing an issue.

    Understanding how these servers are connected helps Developers narrow down the potential cause of an issue.

---

## Paper: The Playable Server

Paper runs Minecraft gameplay. It loads worlds, processes player actions and entities, and runs the plugins that provide most in-game features. ERRSA uses separate Paper instances for `Primary`, Events, and `Testing`.

A server is not the same as a world:

- One paper server can contain several worlds, such as Survival, Creative, and Legacy Lake are all on `Primary`.
- Each paper server has its own process, console, startup settings, logs, installed plugin files, and local world files.
- Separate paper server files do not guarantee separate external data. Two instances could still connect to the same database, service, or permission system if configured that way.

### Typical Paper Files

Each Paper Server has its own files, configurations, plugins, logs, and Minecraft worlds. Although the contents may differ 
between servers, their general file structure is similar.

A typical Paper Server file structure may look like this:

```text
paper/
├── paper.jar
├── server.properties
├── bukkit.yml
├── spigot.yml
├── config/
│   ├── paper-global.yml
│   └── paper-world-defaults.yml
├── plugins/
│   ├── ExamplePlugin.jar
│   └── ExamplePlugin/
│       └── config.yml
├── logs/
│   └── latest.log
├── crash-reports/
├── world/
├── world_nether/
└── world_the_end/
```

| Item | Purpose |
| --- | --- |
| `paper.jar` | Contains the Paper server software and is used to start the Minecraft server. The version of this software determines which Minecraft version the server runs. The actual filename may vary. |
| `server.properties` | Contains standard Minecraft server settings, such as the default game mode, difficulty, view distance, and maximum player count. |
| `bukkit.yml` and `spigot.yml` | Contain additional server settings inherited from Bukkit and Spigot, the software that Paper was built upon. |
| `config/` | Contains Paper-specific settings that control server behavior, performance, and default world settings. |
| `plugins/` | Contains installed Paper plugin `.jar` files and folders containing their configurations and locally stored data. |
| `logs/` | Contains records of server activity, including player connections, console messages, plugin errors, and warnings. |
| `crash-reports/` | Contains diagnostic reports generated by certain server crashes. |
| World folders | Contain Minecraft world data, including terrain, entities, and other information necessary to preserve each world. |

Plugin files and their management will be discussed further in [Module 2 · Plugins](mod2.md){ data-preview }.

!!! example "Why separate server instances matter"
    A Developer modifies a plugin on the `Testing` Server, causing the server to fail to start. Because the `Testing` and `Primary` 
    Servers are separate instances, the `Primary` Server can continue operating without interruption.

    However, separate server instances do not necessarily mean that all of their data is separate. If both servers are configured 
    to use the same database or external service, changes made on the `Testing` Server could still affect information used by the `Primary` Server.

    Developers should understand which resources are shared between servers before making changes.

---

## Plugins, Data & Connected Services

Plugins add capabilities to Velocity or Paper without changing Minecraft's original source code or requiring all players to install a client-side mod. They are generally distributed as .jar files and may have their own configuration and data folders.

> Examples already used on ERRSA include:
>
> - [EssentialsX](../../plugins/server-and-infrastructure/essentials.md){ data-preview } for common commands
> - [GriefPrevention](../../plugins/permissions-and-moderation/griefprevention.md){ data-preview } for claims
> - [CoreProtect](../../plugins/permissions-and-moderation/coreprotect.md){ data-preview } for activity records
> - [LuckPerms](../../plugins/permissions-and-moderation/luckperms.md){ data-preview } for permissions

Not every plugin affects the same area:

| Scope                                       | Example of what it means |
|---------------------------------------------| --- |
| **One Paper server**                        | A plugin installed only on `Primary` changes behavior there. |
| **Proxy Server**                            | A Velocity plugin can affect connections or network-level behavior. |
| **Multiple servers through shared storage** | Services using the same database may read or modify common data. |
| **External service**                        | A Minecraft plugin may exchange information with Discord, SQL, Power Automate, or a hosted web service. |

Some plugins communicate through an API (Application Programming Interface), a defined way for software to interact 
with other software. Others share information through a database or external service.

For example, a plugin installed on multiple Paper servers may store player data independently until its configuration 
is set to use a shared database. Conversely, a copied plugin configuration may still point to a live database. Before testing a 
change on the `Testing` Server, verify the database and service connections so live player data is not affected.

Plugin structure are discussed further in [Module 2 · Plugin Management](mod2.md){ data-preview }.

---

## Minecraft Versions & Player Compatibility

Developers should distinguish three separate version numbers:

| Term | Meaning                                                                                                           |
| --- |-------------------------------------------------------------------------------------------------------------------|
| **Minecraft Java Edition version** | The Minecraft protocol and features used by a Java client, such as Minecraft 1.21.4 or a newer release.           |
| **Paper server version** | The Minecraft release supported by the Paper executable running a Paper server. |
| **Java runtime (JVM) version** | The software that executes compiled Java code, including Paper, Velocity, and many plugins. This has its own version requirements. |

A plugin can be compatible with the Minecraft server version but incompatible with its Java runtime, or vice versa. More
detailed compatibility checks come in [Module 2 · Plugin Management](mod2.md){ data-preview }.

### Java Edition: ViaVersion

ERRSA MC uses a plugin called [ViaVersion](https://viaversion.com/) on the Velocity proxy server. It allows supported 
newer Minecraft Java Edition clients to connect to an older Java Edition server by translating network packets between versions.

For example, a server running Minecraft 1.18.2 could allow a player using Minecraft 1.21.11 to connect, provided the installed 
ViaVersion release supports that combination. The server still runs its original gameplay version; newer blocks and features 
are not added. ERRSA MC does not support older clients connecting to a newer server.

### Bedrock Edition: Geyser & Floodgate

ERRSA also supports Bedrock players through two related tools:

- [Geyser](../../plugins/server-and-infrastructure/geyser-spigot.md){ data-preview } translates the Bedrock protocol so players can connect to the Java-based network.
- [Floodgate](../../plugins/server-and-infrastructure/floodgate.md){ data-preview } supports Bedrock account access without requiring each Bedrock player to own or authenticate using a Java Edition account.
  
ERRSA runs the connection-facing components at the proxy, with additional Paper-side Floodgate functionality where
  needed. The precise placement matters when using Paper-side integrations or Floodgate's API. This is a connection and
  identity system, not just a version converter.

Bedrock usernames are prefixed with `.` on ERRSA MC to distinguish them from Java usernames. These compatibility plugins 
must be kept up to date. When Minecraft releases an update, players may temporarily be unable to connect until the relevant 
plugin supports it. Some mechanics and plugin features may also behave differently across editions.

---

## Scope, Safety & Developer Responsibility

Architecture matters because a Developer can accidentally affect more than the system currently being worked on.

Before changing anything, establish which server you are accessing, what the change touches, whether it depends on shared 
resources, and who has approved it.

!!! danger "Access is not authorization"
    A Developer's technical permissions may allow broad changes, but production actions still require judgment and the 
    approvals defined by ERRSA leadership. Protect credentials, document approved changes, and stop to ask when the impact is uncertain.

---

<nav class="handbook-next" aria-label="Continue reading">
  <a href="../mod2/">
    <span class="handbook-next__copy"><small>Next section</small><strong>Module 2 · Plugin Management</strong><span>Learn how plugins fit together and how to manage them safely.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>