---
tags:
  - DEV
  - SERVER LEAD
---

# Plugin Development Learning Path

This optional resource accompanies [Module 3 · Plugin Development](mod3.md){ data-preview }. You may learn the same skills through other courses or practical experience.

## Overview

This curriculum assumes **no previous programming experience**, but experienced Java developers may demonstrate
proficiency and advance faster. It is a sequence of independent study, exercises, practical projects, and review
checkpoints - an optional route, not a requirement to complete the Developer learning modules.

The lessons below are called **Stages 1–11**.

### How Each Stage Works

1. **Study:** Complete the assigned documentation or tutorial sections.
2. **Practice:** Implement the exercises independently.
3. **Build:** Complete a practical project or extend the ongoing project.
4. **Verify:** Demonstrate functionality and explain your choices.
5. **Advance:** Move on after satisfying the completion requirements.

!!! tip "Competency matters more than hours"
  The times below are planning estimates for beginners, not deadlines. If you already know a subject, demonstrate the completion requirements rather than repeating introductory exercises unnecessarily.

### Curriculum Overview

| Stage | Subject | Estimated time |
| --- | --- | --- |
| 1 | Java Programming Fundamentals | 12–20 hours |
| 2 | Object-Oriented Java & Collections | 8–12 hours |
| 3 | Development Tools & Git | 4–6 hours |
| 4 | Your First Paper Plugin | 4–6 hours |
| 5 | Events, Commands & Permissions | 6–10 hours |
| 6 | Configurations & Data Persistence | 6–10 hours |
| 7 | Scheduling, Async & Performance | 6–10 hours |
| 8 | Plugin Integrations & APIs | 6–10 hours |
| 9 | Databases & Advanced Systems | 8–12 hours |
| 10 | Testing, Security & Release Workflow | 6–10 hours |
| 11 | Final ERRSA Plugin Project | 10–20 hours |

**Estimated total:** 76–126 hours for a beginner. Actual time depends on experience and the scope of the final project.

### Stage 1 — Java Programming Fundamentals

**Level:** Beginner · **Estimated time:** 12–20 hours

**Objective:** Learn Java fundamentals before working with Minecraft APIs.

**Required learning:**

- [Dev.java — Learn Java](https://dev.java/learn/) — start with getting started and language basics.
- [Dev.java — Java Language Basics](https://dev.java/learn/language-basics/) — review variables, control flow,
  methods, and related language concepts.

**Optional practice:** [W3Schools Java Tutorial](https://www.w3schools.com/java/)

**Study topics:** Variables, primitive types, strings, operators, conditionals, `for`/`while` loops, methods,
parameters, return values, arrays, and basic input handling.

**Practice exercises:**

1. Write a program that checks whether a player has enough currency to buy an item.
2. Create a method that calculates a player's reward based on activity.
3. Simulate a command cooldown using timestamps.

**Stage project:** Build a console-based **Minecraft currency calculator** with a menu for checking balances,
earning currency, and making purchases.

**Completion requirements:** The program compiles, handles invalid input, and demonstrates methods, loops, and
conditional logic. You can explain your implementation without following a tutorial line by line.

**Submit:** Source code, instructions for running the program, and sample input/output.

### Stage 2 — Object-Oriented Java & Collections

**Level:** Beginner–Intermediate · **Estimated time:** 8–12 hours

**Objective:** Organize the currency program using classes and reusable behaviors.

**Required learning:**

- [Dev.java — Classes and Objects](https://dev.java/learn/classes-objects/)
- [Dev.java — Collections Framework](https://dev.java/learn/api/collections-framework/)
- [Dev.java — Exceptions](https://dev.java/learn/exceptions/)

**Study topics:** Classes, objects, constructors, encapsulation, access modifiers, inheritance,
interfaces, `List`, `Set`, `Map`, generics, enums, and exception handling.

**Practice exercises:**

1. Create a `PlayerProfile` class with a UUID, balance, and activity statistics.
2. Store multiple player profiles in a `HashMap`.
3. Create an interface for different reward calculation strategies.
4. Handle invalid transactions using appropriate validation and exceptions.

**Stage project:** Extend the calculator into a **multiplayer economy simulator**, separating players, accounts,
and transactions into suitable classes.

**Completion requirements:** The code uses understandable object-oriented design, avoids unnecessary duplication,
and handles invalid operations correctly.

**Submit:** Updated source code and a short explanation of the main classes and how they interact.

### Stage 3 — Development Tools & Git

**Estimated time:** 4–6 hours

**Objective:** Build, track, and share Java projects in a reproducible way.

**Required learning:**

- [IntelliJ IDEA — Getting Started](https://www.jetbrains.com/help/idea/getting-started.html)
- [Gradle — Getting Started](https://docs.gradle.org/current/userguide/getting_started.html)
- [GitHub Skills](https://skills.github.com/) — focus on introductions to GitHub and pull requests.

**Study topics:** IntelliJ navigation, configuring a JDK, Gradle dependencies and tasks, Git repositories, commits,
branches, pull requests, merge conflicts, `.gitignore`, and repository organization.

**Practice exercises:**

1. Open the existing Java project in IntelliJ.
2. Configure a Gradle build for it.
3. Create a practice GitHub repository and push the project.
4. Make a change on a separate branch.
5. Open a pull request and review the differences.

**Completion requirements:** Produce a GitHub repository with the working project, a README, meaningful commits, and
a pull request.

**Submit:** Repository link and pull request link. [Module 8 · Documentation & Version Control](mod8.md){ data-preview } covers ERRSA's
complete collaboration and release procedures; this stage teaches only what you need to complete the coding exercises.

### Stage 4 — Your First Paper Plugin

**Estimated time:** 4–6 hours

**Objective:** Create and load a basic Paper plugin on a local server.

**Required learning:**

- [Paper — Project Setup](https://docs.papermc.io/paper/dev/project-setup/)
- [Paper — How Plugins Work](https://docs.papermc.io/paper/dev/how-do-plugins-work/)
- [Paper — plugin.yml](https://docs.papermc.io/paper/dev/plugin-yml/)

**Study topics:** Paper API dependencies, plugin structure, `JavaPlugin`, `onEnable()`, `onDisable()`,
plugin metadata, building a JAR, and interpreting startup errors.

**Practice exercises:**

1. Create a Paper plugin project from scratch.
2. Log a message when the plugin enables and disables.
3. Register the required metadata using the plugin descriptor appropriate to your project.
4. Build the plugin and install it on a **local Paper server**.
5. Intentionally introduce a safe error in your practice project and learn to identify it from logs.

**Stage project:** Create **DeveloperUtilities**, a plugin that starts successfully and reports its
version and startup status.

**Completion requirements:** The plugin builds, loads without errors, and shuts down cleanly.

**Submit:** Source repository, compiled JAR, and a short startup log excerpt.

### Stage 5 — Events, Commands & Permissions

**Estimated time:** 6–10 hours

**Objective:** Make your plugin respond to player activity and authorized commands.

**Required learning:**

- [Paper — Event Listeners](https://docs.papermc.io/paper/dev/event-listeners/)
- [Paper — Command API](https://docs.papermc.io/paper/dev/command-api/basics/introduction/)
- [Paper — plugin.yml command and permission metadata](https://docs.papermc.io/paper/dev/plugin-yml/)

**Study topics:** `@EventHandler`, event cancellation and priority, command arguments, command suggestions,
console versus player command senders, permission nodes, validation, and user-facing error messages.

**Practice exercises:**

1. Send a custom welcome message when a player joins.
2. Implement `/devinfo`.
3. Create `/devreward <amount>` with numerical input validation.
4. Restrict reward commands to authorized users.
5. Test behavior for an ordinary player, a player without permission, and the console.

**Stage project:** Extend **DeveloperUtilities** with commands, listeners, and permissions.

**Completion requirements:** Valid and invalid inputs are handled safely, permissions are enforced, and
listeners perform their intended actions.

**Submit:** Updated JAR, command examples, and evidence of permission testing.

### Stage 6 — Configurations & Data Persistence

**Estimated time:** 6–10 hours

**Objective:** Build configurable behavior and preserve selected data between restarts.

**Required learning:**

- [Paper — Plugin Configuration](https://docs.papermc.io/paper/dev/plugin-configurations/)
- [Paper — Persistent Data Container](https://docs.papermc.io/paper/dev/pdc/)

**Study topics:** YAML defaults and validation, safe configuration reloads, player UUIDs, `PersistentDataContainer`,
file-based persistence, and choosing where data should live.

**Practice exercises:**

1. Move welcome messages and reward amounts into `config.yml`.
2. Create a configuration reload command with suitable permissions and validation.
3. Store a player's reward total in an appropriate persistent location.
4. Verify data survives a full server restart.
5. Handle missing or malformed configuration values without corrupting data.

**Stage project:** Create a configurable **activity reward system** with persistent player statistics.

**Completion requirements:** Settings can be changed without recompiling, data survives restarts, and bad
configuration values are handled safely.

**Submit:** JAR, example configuration, and before/after restart evidence.

### Stage 7 — Scheduling, Async & Performance

**Estimated time:** 6–10 hours

**Objective:** Schedule work without freezing the game server or accessing unsafe APIs from background threads.

**Required learning:**

- [Paper — Scheduling](https://docs.papermc.io/paper/dev/scheduler/)
- [Paper — Plugin Lifecycle](https://docs.papermc.io/paper/dev/how-do-plugins-work/)

**Study topics:** Server ticks, delayed and repeating tasks, synchronous versus asynchronous execution,
main-thread safety, cooldowns, cancellation, expensive event handlers, and resource cleanup.

**Practice exercises:**

1. Schedule a delayed player message.
2. Create a repeating activity timer.
3. Implement a cooldown without blocking the server thread.
4. Move a simulated slow data operation off the main thread, using safe task coordination.
5. Cancel or clean up tasks when the plugin disables.

**Stage project:** Implement a timed reward system with cooldowns and appropriate asynchronous data handling.

**Completion requirements:** The plugin avoids blocking the main thread, does not access thread-unsafe server
APIs asynchronously, and cleans up its resources.

**Submit:** Code showing task scheduling and a short explanation of which operations run synchronously or
asynchronously and why.

### Stage 8 — Plugin Integrations & APIs

**Estimated time:** 6–10 hours

**Objective:** Use another plugin's public API without making your plugin fragile when integrations are unavailable.

**Required learning:**

- [Paper — Plugin Development Documentation](https://docs.papermc.io/paper/dev/)
- [LuckPerms Developer Wiki](https://luckperms.net/wiki/Developer-API)
- [PlaceholderAPI Wiki](https://wiki.placeholderapi.com/)
- [Velocity — Plugin Messaging](https://docs.papermc.io/velocity/dev/plugin-messaging/)

**Study topics:** Hard and soft dependencies, plugin APIs, version compatibility, LuckPerms integration,
PlaceholderAPI expansions, cross-server communication fundamentals, and graceful failure.

**Practice exercises:**

1. Detect whether an optional dependency is installed.
2. Use a documented API from another plugin.
3. Expose a custom PlaceholderAPI placeholder.
4. Disable an optional integration gracefully when its dependency is missing.

**Stage project:** Integrate your activity reward plugin with at least one supported external API.

**Completion requirements:** Integration works when its dependency is available, fails safely when absent,
and avoids unnecessary coupling between plugins.

**Submit:** Integration code and test results both **with** and **without** the optional dependency.

!!! warning "Cross-server communication"
  Network messages and integrations can cross security boundaries. Never trust client-originated or
  unverified messages as though they came from the proxy. More detailed integration architecture belongs in [Module 4](mod4.md){ data-preview }.

### Stage 9 — Databases & Advanced Systems

**Estimated time:** 8–12 hours

**Objective:** Persist larger amounts of data while keeping queries safe and gameplay responsive.

**Required learning:**

- [Paper — Using Databases](https://docs.papermc.io/paper/dev/using-databases/)
- [MySQL Reference Manual](https://dev.mysql.com/doc/refman/8.4/en/)
- [Java JDBC — Basics](https://docs.oracle.com/javase/tutorial/jdbc/basics/)

**Study topics:** SQL fundamentals, SQLite versus MySQL, JDBC, parameterized statements, connection pooling,
schemas, migrations, asynchronous operations, caching, consistency, and secure credentials.

**Practice exercises:**

1. Create a player statistics table in a **local database**.
2. Insert and retrieve data using prepared statements.
3. Perform database operations without blocking the server thread.
4. Handle temporary connection failures.
5. Verify data consistency after a restart.

**Stage project:** Replace the activity tracker's simple data storage with database-backed persistence.

**Completion requirements:** Queries are parameterized, data remains consistent, temporary failures are
handled safely, and credentials never enter Git history.

**Submit:** Database schema, safe sample configuration without real credentials, and evidence of restart and failure testing.

!!! danger "Use practice credentials and isolated databases"
  Never connect practice plugins to ERRSA's production databases, live verification systems, payment
  workflows, or other real user data. [Module 4](mod4.md){ data-preview } covers ERRSA's external tools and services in greater detail.

### Stage 10 — Testing, Security & Release Workflow

**Estimated time:** 6–10 hours

**Objective:** Make code changes reproducible, reviewable, and safer to deploy.

**Required learning:**

- [Paper — Development Documentation](https://docs.papermc.io/paper/dev/)
- [GitHub — About Pull Requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [GitHub Actions — Quickstart](https://docs.github.com/en/actions/get-started/quickstart)

**Study topics:** Debugging and logging, unit/integration tests, input validation, permissions,
dependency review, performance testing, versioning, CI builds, release notes, and rollback planning.

**Practice exercises:**

1. Write automated tests for reward calculations.
2. Test malformed command arguments and unauthorized access.
3. Create a GitHub Actions workflow that builds the plugin.
4. Prepare a release JAR and changelog.
5. Document installation, configuration, updating, and removal.

**Completion requirements:** The project builds reproducibly, relevant tests pass, the README is complete,
and the release process can be followed by another developer.

**Submit:** CI workflow, test results, a draft release, and complete installation documentation.

!!! info "Module 8 covers ERRSA's Git workflow"
  This stage gives you practical experience with branches, pull requests, and releases.
  Follow [**Module 8 · Documentation & Version Control**](mod8.md){ data-preview }for the team's official repository
  practices, review requirements, versioning, and deployment workflow.

### Stage 11 — Final ERRSA Plugin Project

**Level:** Capstone · **Estimated time:** 10–20 hours

**Objective:** Independently demonstrate the knowledge from the learning path through a custom plugin developed
and tested outside production.

**Project requirements:**

- At least one custom command and event listener.
- Permission enforcement.
- Configurable behavior.
- Persistent data.
- Appropriate scheduling or asynchronous processing.
- Error handling and useful logs.
- An integration with another plugin, **where relevant**.
- Clear code structure and technical documentation.
- A GitHub repository and pull request.
- A demonstration on an isolated test server.

The project should have an approved, achievable scope. It does not need to become a feature on ERRSA's production network.

**Submit:** Source code, compiled JAR, README, example configuration, pull request, and testing evidence.
Be prepared to explain the architecture, dependencies, security choices, and any limitations.

**Assessment rubric:**

| Category | Weight |
| --- | ---: |
| Functionality and requirements | 25% |
| Java code quality and organization | 20% |
| Safety, security, and performance | 20% |
| Testing and debugging | 15% |
| Documentation and Git workflow | 10% |
| Ability to explain implementation | 10% |
| **Total** | **100%** |

!!! success "Completing the learning path"
  Finishing the capstone demonstrates a foundation in Paper plugin development. It does not automatically
  grant authorization to deploy changes or modify every ERRSA system. Production responsibilities and access
  remain subject to staff leadership and review.

---