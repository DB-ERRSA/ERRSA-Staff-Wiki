---
tags:
  - DEV
  - SERVER LEAD
---


# Module 3 · Plugin Development

Plugin development is one of the more technical responsibilities of an ERRSA Developer. Our network uses several 
custom plugins to provide features that existing software either cannot provide or cannot support in the way ERRSA needs.

As discussed in [Module 2 · Plugin Management](mod2.md){ data-preview }, **existing, maintained plugins should be 
evaluated before creating new software**. Custom plugins offer more control, but ERRSA becomes responsible for their 
compatibility, security, testing, documentation, and long-term maintenance.

This module introduces ERRSA's custom plugin ecosystem, the responsibilities associated with maintaining it, the 
development environment, and a **self-guided, 11-stage learning path** from Java fundamentals to a complete Paper plugin.

---

## ERRSA-Owned Plugins

ERRSA maintains custom plugins to support its community, gameplay, administration, and integrations. The Development
team is responsible for keeping their **source code, packaged release files (such as plugin `.jar` files), and technical documentation** organized and
up to date in ERRSA's GitHub organization.

!!! tip "Learn their roles before their code"
    You do not need to memorize every command or understand every class in ERRSA-owned plugins immediately. Start by 
    learning what each plugin does, which server or service it interacts with, where its source is located, and how it 
    affects other ERRSA systems.

### Core Systems and Integrations

=== "ERRSA-MC-Core"

    [Plugin documentation](../../plugins/server-and-infrastructure/errsa-mc-core.md){ data-preview }
 
    **Purpose:** Combines smaller ERRSA-specific functions into a shared plugin instead of maintaining many separate 
    plugins for simple features.
 
    **Key features:** Diamond selling, form commands, Discord-bot compatibility related to 
    Geyser/Floodgate/ViaVersion, server-handbook webhooks, inventory auditing for possible duplication, exploit-related 
    logging, End-portal rerouting, and spawn portals.
 
    **References:** [ERRSA-MC-Core documentation](https://github.com/DB-ERRSA/ERRSAMCCore)

=== "PlayerInitialization"

    [Plugin documentation](../../plugins/server-and-infrastructure/playerinitialization.md){ data-preview }
 
    **Purpose:** Supports the player verification process, including the ability to associate a player with a student 
    identity when required for conduct-related cases.
 
    **Key features:** SQL integration, Power Automate communication, student email validation, and verification status handling.
 
    **Reference:** [Module 6 · PlayerInitialization](mod6.md){ data-preview }

=== "EventBridge"

    [Plugin documentation](../../plugins/server-and-infrastructure/eventbridge.md){ data-preview }
 
    **Purpose:** Simplifies network access and event management for ERRSA MC staff.
 
    **Key features:** Server/world travel access, whitelists, permissions, automated event operation, and cleanup.
 
    **References:** [EventBridge documentation](https://github.com/DB-ERRSA/EventBridge)

=== "VIPBridge"

    [Plugin documentation](../../plugins/server-and-infrastructure/vipbridge.md){ data-preview }
 
    **Purpose:** Automates VIP-related perks and purchase workflows.
 
    **Key features:** VIP promotion, purchase announcements, custom tokens, token distribution and redemption, token 
    shop logic, and form integrations.
 
    **References:** [VIPBridge documentation](https://github.com/DB-ERRSA/VIPBridge)

### Gameplay and Progression

=== "Rank Progression"

    [Plugin documentation](../../plugins/gameplay-and-progression/rank-progression.md){ data-preview }
 
    **Purpose:** Encourages longer-term participation through playtime-based progression.
 
    **Key features:** Earnable ranks based on playtime, cosmetics, and additional commands.
 
    **References:** [Rank Progression documentation](../../plugins/gameplay-and-progression/rank-progression.md){ data-preview }

=== "Guilds"

    [Plugin documentation](../../plugins/gameplay-and-progression/guilds.md){ data-preview }
 
    **Purpose:** Encourages players to collaborate and participate in community activities.
 
    **Key features:** Guild creation and management, leveling, seasonal competition, and guild claims.
 
    **References:** [Guilds documentation](https://github.com/DB-ERRSA/Guilds)

=== "PlayerQuests"

    [Plugin documentation](../../plugins/gameplay-and-progression/playerquests.md){ data-preview }
 
    **Purpose:** Allows players to offer in-game currency in exchange for tasks completed by other players.
 
    **Key features:** Quest creation, Litematica-related blueprint integration, Bedrock blueprint display, 
    Java blueprint support without Litematica, ratings, and Guilds integration.
 
    **References:** [PlayerQuests documentation](https://github.com/DB-ERRSA/PlayerQuests)

=== "BannerBuilder"

    [Plugin documentation](../../plugins/gameplay-and-progression/bannerbuilder.md){ data-preview }
 
    **Purpose:** Extends banner customization beyond vanilla limits.
 
    **Key features:** Expanded banner patterns, banner copying, and configurable limits and shop-related behavior.
 
    **References:** [BannerBuilder documentation](https://github.com/DB-ERRSA/BannerBuilder)

Maintain this inventory as ERRSA's custom plugin collection changes. For each new project, document its purpose, repository, supported platforms, dependencies, and configuration.

---

## Developer Responsibilities

ERRSA Developers maintain and improve existing custom plugins and may build new features 
**when there is an approved need**. Having access to development tools does not automatically authorize changes 
to production.

| Responsibility | Typical work | Important consideration |
| --- | --- | --- |
| **Bug fixes and patches** | Reproduce a reported issue, change a small piece of code, and validate the fix. | Avoid introducing unrelated changes. |
| **Routine maintenance** | Review dependencies, address warnings, and keep code/documentation current. | Assess compatibility and security before updating. |
| **Minecraft and Java compatibility** | Adapt plugins after Paper, Minecraft, API, or Java runtime changes. | A newer runtime does not always require new Java syntax; APIs and dependencies may be the real issue. |
| **Approved feature development** | Implement a focused feature or adjust an existing workflow. | Clarify requirements and obtain authorization first. |
| **Server resets and upgrades** | Prepare and test custom plugins for an approved server reset or major version upgrade. | Coordinate with Server Leads; never treat this as an unsupervised beginner task. |
| **Documentation and releases** | Update README files (the project overview shown on GitHub), configuration notes, changelogs, and player instructions. | Write documentation that helps another Developer understand and maintain your work. |

### A Typical Development Task

1. **Define the problem.** Describe what should happen, what actually happens, and which feature or users are affected.
2. **Coordinate.** Confirm scope, priorities, and any required Server Lead approval.
3. **Research.** Read the existing code, documentation, logs, and relevant APIs.
4. **Make a focused change.** Work in a Git branch (a separate line of changes) and avoid changing unrelated features.
5. **Build and test.** Coordinate access and use of the shared `Testing` Server with the Server Lead.
6. **Review.** Document what changed, testing results, and possible risks.
7. **Release and document.** Follow the approved deployment process and update technical and player-facing documentation.

### Documentation Is Part of Development

Every maintained plugin should have documentation appropriate to its complexity, including:

- **README:** The project overview displayed on its GitHub repository home page. What the plugin does, where it runs, how to build it, and basic setup.
- **Dependencies:** Required and optional plugins, APIs, Java versions, and services.
- **Configuration:** Important settings, examples, and any migration considerations.
- **Build/release instructions:** How a developer produces the correct `.jar` and identifies its version.
- **Changelog:** Important player-facing changes, fixes, and compatibility updates.
- **Troubleshooting notes:** Known issues, expected logs, and common errors and their causes.

Update the [ERRSA Minecraft Player Handbook](https://errsa-minecraft-handbook.onrender.com/handbook.html) 
when an approved change introduces or changes player-facing functionality. The Player Handbook is for player-facing 
documentation only; source code, technical details, and maintenance instructions belong in developer documentation.

!!! warning "Do not deploy solely because the plugin builds"
    A successful build proves that a compilation step completed; it does **not** prove the plugin behaves correctly, preserves player data, or is safe on the production network.

---

## Development Environment

Although code can be written in a simple text editor, an **Integrated Development Environment (IDE)** provides tools for 
organizing projects, navigating code, compiling, and debugging.

ERRSA recommends [IntelliJ IDEA](https://www.jetbrains.com/idea/) because its Java-focused workflow is approachable for
new plugin Developers. This is a recommendation, not a requirement; use whichever IDE you are comfortable with.

### Tools You Will Need

| Tool | Purpose | Where to start |
| --- | --- | --- |
| IntelliJ IDEA | Write, navigate, build, and debug code. | [JetBrains IDEA documentation](https://www.jetbrains.com/help/idea/getting-started.html) |
| Java Development Kit (JDK) | Compile Java source and provide development tools. | [Dev.java — Getting Started](https://dev.java/learn/getting-started/) |
| Maven or Gradle | Download required libraries, compile Java code, run tests, and package the plugin into a `.jar`. | [Maven Getting Started](https://maven.apache.org/guides/getting-started/) / [Gradle Getting Started](https://docs.gradle.org/current/userguide/getting_started.html) |
| Git | Track and compare source changes. | [Git — Getting Started](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) |
| GitHub | Host repositories and collaborate through branches and pull requests. | [GitHub Skills](https://skills.github.com/) |
| Local Paper server | Safely test practice plugins without affecting ERRSA production. | [Paper downloads](https://papermc.io/downloads/paper) |

Maven is recommended for beginners because its standard project conventions make it easier to navigate different plugins. Gradle is also supported. The optional learning path uses Gradle for consistency; existing projects should retain their configured build tool.

### Setting Up Your Development Tools

1. Install IntelliJ IDEA (or your preferred IDE) and the Java Development Kit (JDK) required by the target server.
2. If using IntelliJ, install the optional [Minecraft Development plugin](https://plugins.jetbrains.com/plugin/8327-minecraft-development) through Settings → Plugins.
3. Follow the [Paper project setup guide](https://docs.papermc.io/paper/dev/project-setup/) to create your first plugin project using Maven or Gradle, or open an existing repository.
4. Follow the project's build instructions and test the resulting `.jar` on a local Paper server, separate from ERRSA production.

Check the target Minecraft, Java, and API versions before choosing dependencies.

### Reading a Plugin Project

A small Gradle-based Java Paper plugin might look like this:

```text
DeveloperUtilities/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── org/example/developerutilities/
│   │   │       ├── DeveloperUtilities.java
│   │   │       ├── commands/
│   │   │       └── listeners/
│   │   └── resources/
│   │       ├── plugin.yml
│   │       └── config.yml
│   └── test/
│       └── java/
├── build.gradle.kts
├── settings.gradle.kts
├── gradlew
├── gradlew.bat
└── README.md
```

This is an **illustrative** layout, not a guarantee about every plugin you come across. Source folders and package 
structures vary by project. Maven uses `pom.xml`; Gradle uses `build.gradle` or `build.gradle.kts`. Both commonly 
use `src/main/java` and `src/main/resources`, but projects may customize the layout.

| Component | Purpose |
| --- | --- |
| Main Java class | The entry point identified in plugin metadata; often named after the plugin, but the class name is not fixed. |
| Command classes | Optional classes commonly used to organize command logic. |
| Listener classes | Optional classes commonly used to organize event-handling logic. |
| `plugin.yml` / `paper-plugin.yml` | Declares plugin metadata and, depending on the format, related registration details. |
| `config.yml` | An optional developer-created resource containing default configuration settings; the plugin can copy it into its data folder. |
| Build file (`pom.xml` or `build.gradle[.kts]`) | Declares dependencies, Java settings, and how to build the plugin. |
| Tests (optional) | Automated code checks, when provided, that supplement manual gameplay testing. |

**Before editing an existing project**, find its main class, configuration files, and the classes related to the feature. 
Review the build file to understand its dependencies and Java version. Follow the logic in the code from beginning to 
end to understand how the feature is implemented.

---

## Self-Guided Plugin Development Learning Path

Programming is an extensive subject, and teaching all of Java, development tools, and good coding practices is outside 
the scope of these modules. To help you learn, we have assembled an optional, 
self-guided [Plugin Development Learning Path](plugin-development-learning-path.md){ data-preview }. You are encouraged 
to use other dedicated learning resources if they suit you better.

---

## Transitioning to ERRSA Development

Once you can demonstrate the necessary programming skills, begin with smaller supervised tasks in an

A sensible progression is:

1. Read the plugin's README, configuration, and build file.
2. Build its current source code without changing functionality.
3. Locate one command, event handler, or feature and explain how it works.
4. Research a small assigned bug or documentation issue.
5. Propose a focused fix on a separate branch.
6. Test the change and submit it for review.
7. Take on larger tasks as experience and authorization increase.

The goal is to maintain plugins that **future developers can understand and support**, not simply to produce a 
working JAR once.

---

## Resources

### Custom Plugin Documentation

- [ERRSA-MC-Core documentation](../../plugins/server-and-infrastructure/errsa-mc-core.md){ data-preview }
- [PlayerInitialization documentation](../../plugins/server-and-infrastructure/playerinitialization.md){ data-preview }
- [VIPBridge documentation](../../plugins/server-and-infrastructure/vipbridge.md){ data-preview }

### External Development Resources

- [IntelliJ IDEA Documentation](https://www.jetbrains.com/help/idea/)
- [Gradle User Manual](https://docs.gradle.org/current/userguide/userguide.html)
- [PaperMC Plugin Development](https://docs.papermc.io/paper/dev/)
- [PaperMC Velocity Development](https://docs.papermc.io/velocity/dev/)
- [GitHub Skills](https://skills.github.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

### Learning & Courses

Learning to develop is a continuous process. AI can help explain unfamiliar code, answer questions, and suggest approaches, 
but it cannot replace understanding programming fundamentals. You are responsible for reviewing, understanding, testing, and 
maintaining any code you submit, including AI-generated code.

- [Optional ERRSA Plugin Development Learning Path](plugin-development-learning-path.md){ data-preview }
- [Dev.java — Learn Java](https://dev.java/learn/)

---

<nav class="handbook-next" aria-label="Continue reading">
  <a href="../mod4/">
    <span class="handbook-next__copy"><small>Next section</small><strong>Module 4 · External Tools</strong>
    <span>Learn how ERRSA plugins communicate with databases, Discord, APIs, and other systems.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>
</nav>
