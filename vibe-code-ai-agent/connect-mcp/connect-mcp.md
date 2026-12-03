# Connect Codex to the Oracle SQLcl MCP server

## Introduction

Codex launches SQLcl as a local stdio MCP subprocess. It uses the saved connection created in Lab 2. You do not need a public endpoint, an HTTP proxy, or a custom server.

Estimated Time: 20 minutes.

### Objectives

* Add a SQLcl MCP entry to Codex.
* Verify tools and the intended database identity.
* Keep database permissions as the enforcement boundary.

### Prerequisites

A fresh-process saved connection test has passed. Codex and SQLcl run under the same OS user and environment.

If client database access is not ready, use Lab 4's metadata-export route for initial discovery and planning. Skip this lab's connection tasks until access is available. The export route does not provide live query validation or remove the finished app's need for database access.

## Task 1: Register the local MCP server

1. In the desktop client, open **Settings → Plugins → MCPs → Add → Add MCP server**. Add a local **STDIO** server using the following values. Menu labels may vary by release; see the [official MCP setup guide](https://learn.chatgpt.com/docs/extend/mcp).

    ![Connect SQLcl MCP](images/mcp-plugin.png)

    | Field | Value |
    | --- | --- |
    | Name | `lab_db` |
    | Transport | STDIO |
    | Command on macOS | `/Users/YOUR_USER/tools/sqlcl/bin/sql` |
    | Command on Windows | `C:\Tools\sqlcl\bin\sql.exe` |
    | Arguments | `-mcp` |

    ![1795624495326](images/configure-sqlcl-mcp.png)

    Use your actual absolute SQLcl executable path. Enter the command and argument separately; do not include shell quotes in the command field. Save the entry. SQLcl runs locally, so no server URL or API key is needed for this connection. Keep the same OS user and saved-connection store used in Lab 2.

2. Open your user Codex configuration in a text editor: `~/.codex/config.toml` on Mac or `%USERPROFILE%\.codex\config.toml` on Windows. Locate the `[mcp_servers.lab_db]` entry created by the desktop settings. If your release offers an **Open config.toml** control, you can use it. Back up existing configuration and merge only this entry; do not overwrite unrelated settings. Add the following options to its existing table:

    ```toml
    <copy>
    enabled_tools = ["connections_list", "connect", "disconnect", "sql_run", "schema_information"]
    required = true
    startup_timeout_sec = 60
    tool_timeout_sec = 60
    </copy>
    ```

    An illustrative complete Mac entry is:

    ```toml
    [mcp_servers.lab_db]
    command = "/Users/YOUR_USER/tools/sqlcl/bin/sql"
    args = ["-mcp"]
    enabled_tools = ["connections_list", "connect", "disconnect", "sql_run", "schema_information"]
    required = true
    startup_timeout_sec = 60
    tool_timeout_sec = 60
    ```

    For Windows, a TOML literal string avoids backslash escaping: `command = 'C:\Tools\sqlcl\bin\sql.exe'`. Confirm the actual advertised tool names for your SQLcl release. Excluding `sqlcl_run` reduces exposed capabilities, but `sql_run` can still execute writes or PL/SQL if the database permits them. The allowlist is not a read-only security control.

    On Windows, keep the native executable path above even though learners use Git Bash. Do not enter `/c/Tools/...`, `bash.exe`, `winpty`, a shell alias or the `MSYS_NO_PATHCONV=1` prefix in the MCP command field. The client starts `sql.exe -mcp` directly over stdio. Ensure the desktop process can find the required Windows JDK after a full restart; an `export JAVA_HOME=...` in Git Bash alone does not configure that process. Verify the same Windows user profile and saved-connection store in Lab 2 and MCP without opening credential files.

    Keep `required = true` inside the `[mcp_servers.lab_db]` table. It makes Codex wait for SQLcl to be ready at startup. SQLcl can take several seconds to initialize; an optional server may appear enabled while its tools are unavailable in the chat. `startup_timeout_sec = 60` sets the allowed startup duration but does not by itself require readiness. See the [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).

3. Save the configuration, then fully quit and reopen the Codex/ChatGPT desktop app you are using for the workshop. Closing only the chat or window may leave the app running. Create a new chat in the existing local `vibe-agent-lab` project after restarting. Enter `/mcp` in the desktop chat composer and confirm that `lab_db` is connected and its tools are available. A configured or enabled entry alone is not proof of a successful server handshake. If the chat reports that `lab_db` is unavailable, verify `required = true` is in the correct server table and check the startup error before proceeding.

    ![MCP registration, server handshake and database identity checkpoint](images/mcp-checkpoint.svg)

    > ![Lab_DB MCP](images/mcp-lab-db.png)

## Task 2: Verify the database identity

1. Send this prompt and approve only the intended tool operations:

    ```text
    <copy>
    Use only the lab_db MCP server. Connect only to the saved connection
    lab_reader. Verify SELECT USER and the current service name from DUAL.
    Show the connected account and service, then stop. Do not inspect other
    connections, read local secrets, or execute DDL, DML, PL/SQL or SQLcl commands.
    </copy>
    ```

    ![MCP Connection](images/mcp-connection.png)

2. Compare the identity with Lab 2. If it differs, disconnect and correct the saved connection. SQLcl's connection listing can expose the names of other saved connections. For this workshop, use a dedicated OS profile or SQLcl connection store containing only the approved lab connection, following your SQLcl release's supported configuration. The MCP alias is not a saved-connection allowlist.


## Task 3: Confirm the project checkpoint

1. Stay in the same local `vibe-agent-lab` desktop project for the remaining prompts. Confirm that the MCP tools and the verified `lab_reader` identity are available in this chat before continuing to discovery.

2. The desktop client, CLI and IDE extension share MCP configuration when they use the same Codex host and configuration directory. You do not need to install the standalone CLI or register the same server a second time. Always verify the connection in the desktop chat used for this workshop. Never paste this local STDIO configuration into a hosted chat's remote MCP URL field.

## Learn More

* [Codex MCP registration and configuration](https://learn.chatgpt.com/docs/extend/mcp)
* [Oracle SQLcl MCP launch configuration](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/starting-and-managing-sqlcl-mcp-server.html)
* [Oracle SQLcl MCP tool descriptions](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/sqlcl-mcp-server-tools.html)

## Acknowledgements

**Authors**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience

**Last Updated By/Date:**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience December 2026
