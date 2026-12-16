---
tags:
- DEV
- SERVER LEAD
---

# Module 5 · Troubleshooting

Troubleshooting is one of the core responsibilities of a Developer. Developers should be able to take their 
understanding of the server's architecture, plugins, and external tools and apply that knowledge when troubleshooting issues.

This module focuses on the general approach Developers should take when troubleshooting rather than how to resolve 
specific issues. The [Troubleshooting Page](../../troubleshooting/index.md){ data-preview } is a great place to start. 
It helps identify common issues based on symptoms, but unique or recently discovered problems may not be covered.

!!! tip "Do not be afraid to ask other Developers for help"
    Troubleshooting can be tedious, complicated, and come with risks to the server. Not every Developer will be equally 
    familiar with every system. If another Developer is more familiar with the plugin, tool, or system you are 
    troubleshooting, reach out to them!

---

## Understanding the Issue

Before attempting to resolve an issue, it is important to understand what is actually happening. 
What a player reports may be a symptom of an issue rather than the issue itself.

When beginning troubleshooting, consider the following:

- What is happening, and what is supposed to happen?
- Is the issue affecting one player, multiple players, or the entire server?
- Does the issue occur under specific conditions?
- When did the issue first occur?
- Have any recent changes been made that may be related?

Understanding the scope of the issue can help eliminate potential causes before you begin examining individual systems.

Generally, you should work from the highest level down to the lowest level, gradually narrowing down the potential 
causes until you can isolate the system responsible.

---

## Server Logs & Other Logs

Logs are one of the most useful resources available to Developers when troubleshooting issues.

If an issue is occurring in the Minecraft server, the console and previous server logs are a good place to start. 
Errors and warnings may help identify which plugins or systems are experiencing issues.

However, not every issue will produce an error, and not every error will be related to the issue you are troubleshooting.

Keep in mind that the cause of an issue may also be external to the Minecraft server. As discussed in
[Module 4 · External Tools & Integrations](mod4.md){ data-preview }, many of our external tools have their own logs or run 
histories that can be used while troubleshooting.

Use the information available to narrow down where the issue may be originating from rather than immediately assuming 
the first error you find is the cause.

---

## Identifying Plugin & Other Errors

Developers should be familiar with which plugins and tools are responsible for different server mechanics and how 
those systems communicate with one another.

For example, Plugin A may report an error because it relies on information provided by Plugin B. While Plugin A is 
reporting the error, Plugin B may be the system causing the issue.

This is why understanding plugin dependencies, conflicts, and communication between systems is particularly important 
when troubleshooting.

Always review the available documentation to better understand how the systems involved are intended to function, 
whether the issue is already known, and what potential solutions are available.

It is also important to determine whether an error warrants corrective action. You may encounter errors in the console 
that have no apparent effect on players or other server systems. Consider the impact of the error and whether 
implementing a solution may introduce more issues than it resolves.

---

## Reproducing Issues

Arguably one of the most important parts of troubleshooting is being able to consistently reproduce an issue yourself 
in a safe manner.

Reproducing an issue allows you to better understand the conditions under which it occurs and provides a way to test 
potential solutions. Some issues are not persistent enough to occur again and may have been resolved during a server restart
(classic IT solution: did you turn it off and back on?)

When reproducing an issue, try to isolate individual variables. Changing multiple things at once makes it difficult to determine which change affected the behavior.

Unless the issue is time-sensitive or poses a risk to the server, avoid making immediate changes before you have had an 
opportunity to research and reproduce it. Implementing a solution prematurely may make it more difficult to determine 
what originally caused the issue.

---

## Troubleshooting Crashes

When the server crashes, crash reports (if generated) and server logs can provide valuable information about what was 
occurring leading up to the crash.

As with any other issue, use the information available to narrow down the potential causes. Consider any recent changes, 
plugin errors, and other unusual behavior that may be related.

Depending on the severity of the crash, it may be necessary to prioritize restoring server functionality or protecting 
server data before continuing the troubleshooting.

Coordinate with the Server Lead when determining how to proceed, particularly if the issue involves potential data 
corruption or changes to the Primary Server.

---

## Using the Testing Server

One of the core functions of the Testing Server is to reproduce issues, identify their causes, and test potential 
solutions without affecting the `Primary` Server.

As discussed in [Module 2 · Plugin Management](mod2.md){ data-preview }, changes should be tested before being implemented on the `Primary` Server.

When testing a solution, do not only test whether the original issue has been resolved. Consider what other plugins, mechanics, or external systems may be affected by the change.

Remember that ERRSA MC is made up of many interconnected systems. A solution that resolves an issue in one system may introduce an issue in another.

Once a solution has been implemented, verify that the issue has been resolved and monitor for any unintended behavior.

!!!warning "Always keep the Server Leads updated"
    Being assigned to a troubleshooting task does not give the power to decide if or which solution should be implemented in order to fix the issue. Always keep the Server Leads updated and make changes when given authorization.

---

## Conclusion

There is no single tool or universal solution that resolves every technical issue. Troubleshooting is an iterative 
process of researching the symptoms, testing a possible cause or solution, validating the results, and repeating as necessary. 
Document what you learned so future Developers can build on your work.

---

<nav class="handbook-next" aria-label="Continue reading">
  <a href="../mod6/">
    <span class="handbook-next__copy"><small>Next section</small><strong>Module 6 · Player Initialization</strong>
    <span>Learn how the player registration and initialization process works on the server.</span></span>
    <span class="handbook-next__arrow" aria-hidden="true">→</span>
  </a>
</nav>