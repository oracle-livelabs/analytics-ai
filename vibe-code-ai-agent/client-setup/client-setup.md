# Install ChatGPT and Codex on your client

## Introduction

Use Codex in the desktop client to create a local project and work through the workshop prompts. Use Terminal on macOS or Git Bash on Windows for installing and verifying dependencies, setting up SQLcl connections, and running the generated app. Keep these tools in the same operating-system environment. A hosted chat does not automatically see your laptop's wallet or local MCP configuration.

Estimated Time: 25 minutes, excluding software downloads.

### Objectives

* Install and sign in on Windows or macOS.
* Verify Python, Java and SQLcl.
* Open a dedicated local project and chat in Codex desktop.

### Prerequisites

An approved account, installation rights, and a supported client. Follow your organization's software-distribution process where required. Windows learners use Git Bash with native Windows Python 3.13, Java and SQLcl; WSL is not required.

Complete Task 1 **or** Task 2 for your operating system, then complete Task 3. Task 4 is optional.

## Task 1: Install on macOS

1. Open the [official desktop guide](https://learn.chatgpt.com/docs/app) and follow its download link. Confirm the current hardware and OS requirements, download the Mac installer, open it, and complete the installation. If the installer shows an Applications folder target, drag the app there, then launch ChatGPT from Applications.

    ![Download ChatGPT](images/download-chatgpt.png)

    Open the dmg file and drag the ChatGPT icon to Applications

    ![Move to Applications](images/chatgpt-apps.png)

    Open the application and sign in with your approved account.

2. Open Codex in the desktop client and create a new local project named **vibe-agent-lab**. Installing the chat app alone does not register a database MCP server.

    ![Create Project](images/vibe-agent-lab.png)

    Record the project's actual folder location. In the illustrated setup it is `/Users/YOUR_USER/Documents/ChatGPT/vibe-agent-lab`; your location may differ. Use this same folder throughout the workshop and keep database wallets outside it.

    Create a new chat in this project with local execution selected.

    ![New Chat](images/new-chat.png)


3. Install Python 3.11+ from [Python](https://www.python.org/downloads/macos/) and a supported JDK from [Oracle Java](https://www.oracle.com/java/technologies/downloads/), using their macOS installers. Open Terminal and verify those tools:

    ```bash
    <copy>
    python3 --version
    java -version
    </copy>
    ```


4. Complete certificate setup for the **Python.org macOS installer**. In Finder, open **Applications → Python 3.x**, using the version you just installed, and double-click **Install Certificates.command**. For Python 3.13, the file is at:

    `/Applications/Python 3.13/Install Certificates.command`

    This installer step downloads or updates **Certifi**, a bundle of trusted public CA certificates, and configures that Python installation to find it. These certificates let Python verify TLS server identities. Follow the [official Python macOS installation instructions](https://docs.python.org/3.13/using/mac.html#installation-steps) and confirm that the command reports successful completion.

    This step applies to the Python.org installer; other Python distributions manage certificate trust differently. If your organization supplies Python or requires a different trust source, use its supported certificate setup instead.

    ![Install Certificates](images/install-certs.png)

    Lab 6 checks certificate trust again using the application's actual Python environment before connecting to the database. If verification succeeds using default trust, leave `ADB_TLS_CA_FILE` empty.

5. Download the standalone ZIP from the [Oracle SQLcl downloads page](https://www.oracle.com/database/sqldeveloper/technologies/sqlcl/download/). Choose a release with MCP support and check its JDK requirements. In Terminal, create a `tools` folder under your home directory:

    ```bash
    <copy>
    mkdir -p "$HOME/tools"
    </copy>
    ```

    In Finder, choose **Go → Go to Folder**, enter `~/tools`, and copy the downloaded SQLcl ZIP into that folder. Double-click the ZIP there. The archive creates its own `sqlcl` directory, so do not create another `sqlcl` folder before extracting it. The launcher should be at `~/tools/sqlcl/bin/sql`, not `~/tools/sqlcl/sqlcl/bin/sql`. Preserve any existing installation rather than overwriting it; if you choose another location, use its actual path in subsequent labs.

    Verify the standalone installation and start SQLcl without a database connection:

    ```bash
    <copy>
    "$HOME/tools/sqlcl/bin/sql" -version
    "$HOME/tools/sqlcl/bin/sql" /nolog
    </copy>
    ```

    Enter `exit` at the `SQL>` prompt. The workshop uses this explicit path, so you do not need to change your existing shell PATH or SQLcl installation.


## Task 2: Install on Windows

1. Open the [official Windows guide](https://learn.chatgpt.com/docs/windows/windows-app), follow its download link, complete the installer, launch ChatGPT, and sign in. Use a native local Windows workspace for this lab.

    ![Illustrated Windows download, installer and project selection sequence](images/install-windows.svg)

    If ChatGPT prompts you to finish Windows setup, click **Continue**.

    ![Finish Windows Setup](images/codex-windows-setup.png)

2. Install the developer tools from PowerShell. You can open PowerShell from the Start menu or use the Codex integrated terminal if it is already set to PowerShell. To show the terminal tab in Codex, select the tabs icon at the top right.

    ![Show tabs](images/show-tabs.png)

    ```powershell
    <copy>
    winget install --id Git.Git
    winget install --id OpenJS.NodeJS.LTS
    winget install --id Python.Python.3.13
    winget install --id Microsoft.DotNet.SDK.10
    winget install --id GitHub.cli
    winget install --id Oracle.JDK.21
    winget install --id Oracle.SQLcl --exact --source winget --scope user
    </copy>
    ```

    The default per-user WinGet package location for SQLcl is `%LOCALAPPDATA%\Microsoft\WinGet\Packages\Oracle.SQLcl_Microsoft.Winget.Source_8wekyb3d8bbwe\sqlcl\bin`. Use the actual package location if your WinGet settings differ.

3. Fully quit and reopen the desktop client to pick up Windows PATH changes. In Codex, set the integrated terminal to **Git Bash** under **Settings → General**.

    ![Integrated Terminal](images/integrated-terminal.png)

    Open the integrated terminal.

    ![Open Integrated Terminal](images/open-integrated-terminal.png)

    You can also open the terminal with **Ctrl+`**.

    Verify the following developer tools are installed:

    ```bash
    <copy>
    git --version
    py -3.13 --version
    java -version
    sql -version
    </copy>
    ```

    If `sql` is missing, verify the package's `bin` directory is on your Windows user PATH, then fully restart Codex and reopen Git Bash. If `sql` resolves but fails to start, try `sql.exe -version` and use `sql.exe` in place of `sql` in the Git Bash commands that follow.

    Start SQLcl in Git Bash and enter `exit` at the `SQL>` prompt. The command-scoped prefix preserves the `/nolog` argument when launching the Windows executable from Git Bash.

    ```bash
    <copy>
    MSYS_NO_PATHCONV=1 sql /nolog
    </copy>
    ```

4. Create a new local project named **vibe-agent-lab**. Record its actual folder location and create a new chat in that project with local execution selected.

    ![Create Project](images/create-project.png)

    ![Create Project](images/vibe-agent-lab-windows.png)

    Trust the folder if prompted.

    > **Note** In Git Bash, a Windows project such as `C:\Users\YOUR_USER\Documents\ChatGPT\vibe-agent-lab` is `/c/Users/YOUR_USER/Documents/ChatGPT/vibe-agent-lab`. Use `cd` with your actual path in double quotes, then `pwd` to check the folder. Use native Windows paths in desktop/MCP settings and application configuration.


## Task 3: Verify the client checkpoint

1. Use the dedicated `vibe-agent-lab` project folder created in Task 1 or Task 2. This is the application workspace for the rest of the workshop. Select this project and its local chat in the desktop client before sending prompts.

2. In the project's Codex desktop chat, send this prompt:

    ```text
    <copy>
    Confirm the current working directory and operating system. Do not read
    credential files. Confirm that the working directory is my dedicated
    vibe-agent-lab project folder; if it is not, stop and ask me to open the
    correct folder. Create README.md in this folder describing it as a Python
    application workspace for an approved Oracle database. Do not connect yet.
    </copy>
    ```

    ![Approve Prompt](images/approve-prompt.png)

    Review the proposed file operation and approve it once. Keep normal approval controls enabled; review subsequent operations as they appear.

3. Confirm `README.md` appears inside `vibe-agent-lab`. Keep using this project folder for the remaining labs. Continue only when the desktop chat can work with files in this project and Terminal or Git Bash can launch SQLcl at its installed path. Retain normal approval controls; approve specific setup operations when you understand them.

    ![Open README](images/open-readme.png)

    You can also open the generated README in Visual Studio Code using the desktop client's editor control. See optional Task 4 for editor setup.

## Task 4: Optional — Set up Visual Studio Code and the Codex extension

Visual Studio Code provides an editor for reviewing generated Python files, configuration, tests and changes. Neither VS Code nor its Codex extension is required to complete this workshop. The remaining labs continue in Codex desktop; some screenshots use VS Code for file review.

1. Download the installer for your operating system from [Visual Studio Code](https://code.visualstudio.com/download), follow the [official installation instructions](https://code.visualstudio.com/docs/setup/setup-overview), and launch the editor. If VS Code is already installed, use your existing installation.

2. Select **File → Open Folder** and open the same local `vibe-agent-lab` folder you created in Codex desktop. Use the actual path recorded in Task 1 or Task 2. Confirm that `README.md` appears in the Explorer. You do not need to create a second project or copy the files.

    ![VS Code](images/vs-code-readme.png)

3. If you also want to use Codex inside the editor, follow the installation link in the [official Codex IDE extension guide](https://learn.chatgpt.com/docs/codex/ide). Install the **Codex** extension published by **OpenAI**. You can skip this step and use VS Code only as an editor.

4. Open the **Codex** sidebar. If the icon is not visible, open the Command Palette with **Cmd+Shift+P** on macOS or **Ctrl+Shift+P** on Windows and run **Codex: Open Codex Sidebar**. Complete sign-in with your approved account if prompted. Keep the same local project folder open.

    ![Codex Extension](images/codex-extension.png)

    ![Chat with Codex in VS Code](images/vs-code-codex.png)

5. Return to the project's Codex desktop chat to continue with Lab 2. You can keep VS Code open for file review. If you later choose to run workshop prompts in the extension, verify the project folder, MCP tools and database identity in that client before using database tools; Lab 3 covers those checks. Avoid running simultaneous edits to the same files from both clients.

    You may now **proceed to the next lab**.

## Learn More

* [Desktop installation and sign-in](https://learn.chatgpt.com/docs/app)
* [Desktop MCP server setup](https://learn.chatgpt.com/docs/extend/mcp)
* [Codex IDE extension setup](https://learn.chatgpt.com/docs/codex/ide)
* [Original SQLcl MCP prerequisites](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.2/sqcug/preparing-your-environment.html)

## Acknowledgements

**Authors**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience

**Last Updated By/Date:**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience December 2026
