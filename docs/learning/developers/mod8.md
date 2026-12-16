---
tags:
- DEV
- SERVER LEAD
---

# Documentation & Version Control

Documentation and version control are among the most important responsibilities of a Developer. You have likely already 
heard this, and it will not be your last time:

> **"Assume you will not be the last to work on this system."**

Throughout these modules, you have developed a foundational understanding of the systems that make up ERRSA MC. However, 
reading the learning modules is only the tip of the iceberg. Going over the functionality of every plugin, external tool, 
and system would make these modules unnecessarily long and difficult to navigate.

Instead, these learning modules provide you with the knowledge needed to understand our systems, with references to 
their respective documentation when more information is needed.

We stress the importance of documenting and logging our work to maintain a paper trail. If you come across a feature 
or configuration that was intentionally implemented by another Developer, understanding why it was implemented may 
cause you to reconsider making changes to it.

Without proper documentation and version control, the server would become increasingly difficult to maintain and hand 
off to future Developers and Server Leads. We could even lose access to the most up-to-date source code for our custom 
plugins when a Developer steps down.

The work you do as a Developer should continue to benefit ERRSA long after your time here.

---

## Git and GitHub

Git is a version control software installed locally on your computer that tracks changes made to your files. 
Think of Git as a sophisticated save history for your project.

Git works locally and allows you to create snapshots of your project (called commits), see who made changes, 
review previous versions, and revert changes if necessary. Git also allows you to create separate branches to work on 
new features without affecting the primary version of your project.

GitHub is an online platform used to store, share, and collaborate on projects using Git. These projects are stored 
in what are called repositories.

Multiple Developers can download (clone) the same repository, make changes on their own computers, and upload their 
changes back to GitHub. Beyond storing code, GitHub provides tools for reviewing changes, tracking issues, managing 
projects, and automating builds and deployments.

GitHub is not exclusively used for plugins. As discussed throughout these modules, ERRSA also uses GitHub for 
websites, resource packs, Discord bots, documentation, and other integrations.

Reference the [GitHub tool page](../../tools/github/index.md){ data-preview } for more information on how ERRSA uses GitHub.

---

## Commits and Pushes

Big picture, think of commits and pushes as the sequence of getting changes from your local computer to the repository 
stored on GitHub.

A **commit** is a snapshot of selected changes made to your repository. Committing only affects the repository stored 
locally on your computer.

Every commit requires a short message describing what was changed. Commit messages should be descriptive enough that 
another Developer can understand the purpose of the change without needing to review all of the modified files.

A **push** transfers your local commits to a remote repository, in our case GitHub, on the corresponding branch. Once 
successfully pushed, other Developers with access to the repository can view and retrieve your changes.

A **pull** retrieves changes from the remote repository and integrates them into your local branch. When multiple 
Developers are working on the same project, it is important to keep your local repository up to date.

!!! note "Committing is not pushing"
    Just because you have committed your changes does not mean they are available on GitHub. Make sure important work 
    is pushed to the appropriate branch.

---

## Branches and Pull Requests

Think of a repository's history like a tree. The primary trunk is usually called `main` and typically holds the 
official, stable version of the project.

Creating a branch creates a separate timeline of your project from a specific point in its history. You can write 
code, experiment, and make changes on your branch without directly affecting the `main` branch.

Multiple Developers can work on separate branches simultaneously or collaborate on the same branch.

A **pull request** is a GitHub feature used to propose merging changes from one branch into another. Pull requests 
highlight the exact lines of code that have been added, modified, or deleted, allowing other Developers to review 
the changes.

Developers can leave comments, ask questions, and suggest improvements before the changes are merged into the intended branch.

This provides an opportunity for quality control and helps ensure that Developers understand changes being made to 
systems they may also be responsible for maintaining.

---

## Testing Changes

As discussed in [Module 2 · Plugin Management](mod2.md#using-the-testing-server){ data-preview } 
and [Module 5 · Troubleshooting](mod5.md#using-the-testing-server){ data-preview }, changes should be
appropriately tested before being implemented on the Primary Server.

Version control and the Test Server serve two different purposes. Branches allow us to work on changes without modifying 
the primary version of a project, whereas the Test Server allows us to evaluate how those changes function within the 
server environment.

When proposing changes, be prepared to explain what was changed, why it was changed, and what was tested.

Keep in mind that successfully pushing, merging, or building a project does not necessarily mean it is ready to be deployed.

---

## Versioning, Changelogs, and Deployment

### Versioning

Versioning is the practice of assigning identifiable version numbers to different releases of a project. This allows 
Developers to determine which version is currently being used and what changes have been made between releases.

A common software versioning convention is Semantic Versioning, which follows the format `MAJOR.MINOR.PATCH`.

- **MAJOR:** Changes that break compatibility with previous versions.
- **MINOR:** New features that maintain compatibility.
- **PATCH:** Bug fixes that maintain compatibility.

Git allows us to assign tags to specific points in a repository's history. GitHub Releases can then be created using 
these tags to provide release notes and downloadable files, such as packaged plugin `.jar` files.

!!! note "ERRSA MC Server Versions"
    The server itself follows a slightly different versioning convention. 
    Reference [Section 5.1 of the Staff Handbook](../../documentation/server-version.md#51-version-numbers){ data-preview } for server versioning and release requirements.

### Changelogs

A changelog is a chronological record of significant changes made to a project between versions.

While Git's commit history provides a detailed history of individual changes, a changelog summarizes those changes in a 
more readable format.

Custom plugins may have their own changelogs, while ERRSA MC maintains a separate 
[Server Changelog](../../changelog/releases.md){ data-preview } for updates made to the server.

Developers are responsible for keeping the Server Changelog up to date with approved changes made to plugins, 
configurations, and external systems that affect the server.

### Deployment

Deployment is the process of taking a version of a project and implementing it in an environment where its intended 
users can access it.

For example, deploying a custom plugin may involve installing its packaged `.jar` file on the Primary Server. Deploying 
a website may involve publishing an updated version of its source code through a hosting service.

This Staff Wiki is an example of a project deployed through GitHub Actions. Deployment history and logs can be found under 
the Actions tab of the repository.

Keep in mind that some ERRSA repositories are connected to external services or automated deployments. Changes made to 
these repositories may directly affect live systems.

---

## Documentation

Once again, assume you will not be the last to work on a system.

Documentation is a critical part of maintaining ERRSA MC. Another Developer should be able to understand, operate, and 
maintain a system without relying on the person who originally created it.

However, not all documentation belongs in the same place. Consider who the documentation is intended for and what 
information they need.

### GitHub & Custom Plugins

Before deploying an updated custom plugin from the Test Server to the Primary Server, its corresponding ERRSA GitHub 
repository should be up to date, including a release with the corresponding downloadable `.jar` file.

All custom plugins should have a README containing up-to-date information appropriate to the complexity of the plugin.

As discussed in [Module 3 · Plugin Development](mod3.md#documentation-is-part-of-development){ data-preview }, this information should include:

- Plugin purpose and functionality.
- Commands and permissions.
- Dependencies and configuration defaults.
- General architecture and system functionality.
- Build and setup instructions.
- Changelog and release information.

Documentation should be descriptive but concise. The goal is to provide future Developers with enough information 
to understand and maintain the project using its source files.

!!! warning "Sensitive Information"
    Never include passwords, API keys, database credentials, or other sensitive information in source code, committed 
    configuration files, or documentation.

### Staff Wiki

The Staff Wiki serves as a central location for staff to understand how ERRSA MC operates and where more detailed 
information can be found.

When adding or modifying a plugin, its corresponding documentation should also be added or updated within the Staff Wiki.

Plugin pages are not intended to replace the plugin's official documentation or GitHub README. Instead, they should 
provide a high-level overview of its functionality, how ERRSA uses it, relevant commands and permissions, and references 
to more detailed resources.

Reference the [Plugin Page Template](../../plugins/template.md){ data-preview } when creating new plugin pages.

Some systems may require more extensive documentation within the Staff Wiki, particularly when they involve multiple 
plugins and external tools working together.

[Player Initialization](mod6.md){ data-preview } is a good example of this, as understanding the system requires more 
than simply understanding the PlayerInitialization plugin itself.

### Player Website & In-Game Tutorials

When introducing or modifying player-facing functionality, consider whether the corresponding section of 
the [Player Handbook](https://errsa-minecraft-handbook.onrender.com/handbook.html) and the server's in-game tutorial 
areas should also be updated.

Player-facing documentation should focus on how players interact with the server's mechanics, not how Developers
maintain them or how staff operate staff-only functionality.

### Discord Bot & Staff Records

The Discord Staff Bot is used to maintain historical records of plugin issues, technical findings, player administrative actions, 
and other operational matters.

These records allow future Developers to understand previous issues, what was done to resolve them, and why certain 
decisions were made.

Reference [Section 4.4 of the Staff Handbook](../../documentation/logging-documentation.md#44-incident-records){ data-preview }
for information on maintaining these records.

A conversation in a Discord channel is not a substitute for proper documentation or a saved staff record.

For cross-system investigations, use `/staff case` to link Plugin, Player and General logs as appropriate. 
Use case notes for handoffs and the log Activity view to review previous technical findings. 
See [Moderator Learning Module 6](../moderators/mod6.md#case-references-and-related-records){ data-preview } for more information.

### External Systems

Custom systems that are not necessarily Minecraft plugins should also have documentation appropriate to their complexity.

For projects maintained through GitHub, their READMEs should provide the information needed to operate and maintain them. 
For systems that involve multiple external tools, coordinate with the Server Lead to determine where their documentation 
is best maintained.

### Documentation Overview

| Location | Purpose |
| --- | --- |
| Player Handbook | Player-facing features, mechanics, commands, and tutorials. |
| In-Game Tutorials | Introducing players to server mechanics. |
| Staff Wiki | ERRSA-specific functionality, staff operations, and references to technical documentation. |
| GitHub | Source code, version history, release files, and technical documentation. |
| Server Changelog | Documented updates to ERRSA MC. |
| Discord Staff Bot | Historical records of issues, investigations, and operational decisions. |

Documentation should complement other documentation rather than unnecessarily duplicate it. Where information is 
already maintained elsewhere, provide a reference to it.

---

## Resources

### ERRSA Documentation

- [ERRSA GitHub Organization](https://github.com/DB-ERRSA)
- [GitHub Tool Page](../../tools/github/index.md){ data-preview }
- [Staff Handbook · Server Versions](../../documentation/server-version.md){ data-preview }
- [Staff Handbook · Staff Actions & Records](../../documentation/logging-documentation.md){ data-preview }
- [Plugin Page Template](../../plugins/template.md){ data-preview }
- [Server Changelog](../../changelog/releases.md){ data-preview }

### External Resources

- [GitHub Skills](https://skills.github.com/)
- [GitHub Documentation](https://docs.github.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

---

!!! success "Developer Learning Modules complete"
    Congratulations on completing the Developer Learning Modules! Being a Developer is not just about making systems work. 
    It is about making systems that others can understand, maintain, and continue to improve.

---

<nav class="handbook-next" aria-label="Continue to assessment">
  <a href="../../assessments/developer/">
    <span class="handbook-next__copy"><small>Next step</small><strong>Developer Assessment</strong><span>Review the assessment expectations and prepare to demonstrate your skills.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>
</nav>