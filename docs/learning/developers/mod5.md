---
tags:
  - DEV
  - SERVER LEAD
---

# Troubleshooting 

This module will teach you at a high level, how to perform developer level troubleshooting. Always check the [Troubleshooting Page](../../troubleshooting) which contains diagnostic systems to help staff isolate/determine the system causing the issue.

Developers must be well versed with determining what the problem is, and determining all of the potential solutions. 

!!!note "Do not be afraid to ask help from other Developers"
    Troubleshooting can be very tedious, complicated, and come with high risk to the server's safety. We highly encourage developers to ask each other on help. Ask yourself, is there another developer available who is more versed in this plugin, tool, or other system?

---

## Server logs & other logs

The most effective, efficient, and correct method of troubleshooting is starting at the highest level and work down to the lowest level which narrows down the problem and isolates the system causing the issues.

If this is an issue occuring in the Minecraft server, you will want to check console logs using logs folder in FTP. Server logs may show (not always) apparent plugin/server errors, which may help you narrow down where to start.

The issue may be external to the server, which our external tools have some sort of logging system. For example: Render has there own console logs, PowerAutomate shows individual runs with errors, and Fillout form simarlilarly sshows forms submitted and where they may have failed.

---

## Identifying plugin & other errors

Majority of the time the issue is corresponding with the server which most errors are caused by plugins. Developers should be well versed in understanding what plugins own what mechanics. Logs may show exactly what plugin is having issues but that is not always the case. Plugin dependencies/communication may make Plugin A look like the issue when Plugin B is causing the bugs but not reporting to console.

You may have found error messages in the server logs with plugins with unexpected errors seeming to cause no issues. It is also important to know when a solution is worth implemented. The error may cause no player issues or other issues where the solution implementation may cause more harm.

Always review documentation to check common issues, system structure, and recommended solutions.


---

## Reproducing issues

Arguably the most important part of troubleshooting, is being able to reproduce the issue consistently yourself in a safe manner. This tells you that you found the exact bug which is important for testing solutions, but only when you understand how the plugin in question works.

Due to this section, unless the issue is time critical and must be fixed, we generally recommend postponing correction action and keep current server setup to have the ability to reproduce the issue. When you implement the solution you lose that ability.

---

## Investigating crashes

The server may crash, in these moments the server will generate crash reports that can be found in the FTP near console logs. The issue should be investigated using the previous sections to isolate the issue, make sure you have backup handy if data has been corrupted, restart the system, make any fixes if safe to do so (with permission from server lead).

---

## Test Server 
One of the core functions of the Test Server is to reproduce the issue, make potential authorized fixes with corresponding the solution, and test different aspects the solution may affect. Always think of the system as a multi-level system affecting/communicating with other systems. The Test must be used at all times before making changes to the Primary server this is for: 1. Safety of the server and it's data and 2. keep the Testing Server as a perfect mirror of the Primary server for future updates, system creation, or other troubleshooitng.

---