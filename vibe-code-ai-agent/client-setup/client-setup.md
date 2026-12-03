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

Complete Task 1 **or** Task 2 for your operating system, then complete Tasks 3 and 4. Task 5 is optional.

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


## Task 2: Install on Windows

1. Open the [official Windows guide](https://learn.chatgpt.com/docs/windows/windows-app), follow its download link, complete the installer, launch ChatGPT, and sign in. Use a native local Windows workspace for this lab.

    ![Illustrated Windows download, installer and project selection sequence](images/install-windows.svg)

    > *Screenshot placeholder — Complete the Windows installer and open the signed-in local workspace.*

2. Install [Git for Windows](https://gitforwindows.org/) using your organization's approved installer and include Git Bash. Open **Git Bash** from the Start menu for every Windows shell command in this workshop. It provides Bash and Unix-style utilities while launching native Windows executables; it does not require WSL or a separate Linux installation.

3. Install native Windows **Python 3.13** from [Python](https://www.python.org/downloads/windows/) and a supported Windows JDK from [Oracle Java](https://www.oracle.com/java/technologies/downloads/). Include Python's launcher/PATH option if offered. Match the JDK to the SQLcl release selected in Task 3. Close and reopen Git Bash after installation, then verify:

    ```bash
    <copy>
    git --version
    py -3.13 --version
    java -version
    </copy>
    ```

    If a command is missing, correct the Windows installation/PATH using your approved installation process, then reopen Git Bash. Do not install a Linux or MSYS2 Python/Java distribution for this lab. Fully quit and reopen the desktop client after changing Windows PATH or Java settings; a shell-only `export` does not update an already-running desktop process.

4. Open Codex in the desktop client and create a new local project named **vibe-agent-lab**. Record its actual folder location and create a new chat in that project with local execution selected. Keep wallets outside the project. The standalone Codex CLI is not required for this workshop.

    Use native Windows execution for this walkthrough. SQLcl, Java, Python and the desktop project's local agent must use the same Windows OS account and environment. Git Bash is the learner's shell; MCP launches the Windows SQLcl executable directly. Do not mix a WSL agent, Linux tools or WSL credential stores into this setup.

    In Git Bash, `C:\Tools` is `/c/Tools`, and a Windows project such as `C:\Users\YOUR_USER\Documents\ChatGPT\vibe-agent-lab` is `/c/Users/YOUR_USER/Documents/ChatGPT/vibe-agent-lab`. Use `cd` with your actual path in double quotes, then `pwd` to check the folder. Use native Windows paths in desktop/MCP settings and application configuration; Bash paths belong in Bash commands. Keep configuration and saved connections under the same Windows user profile; if Git Bash's home has been customized, verify it matches the intended profile without displaying credential files.

## Task 3: Install Oracle SQLcl

1. Download SQLcl from [Oracle SQLcl Downloads](https://www.oracle.com/database/sqldeveloper/technologies/sqlcl/download/). Use a release with MCP support, SQLcl 25.2 or later, and check that release's Java requirements. The original MCP prerequisites specify Java 17+; newer SQLcl distributions may require a newer JDK. Install the matching JDK, not an arbitrary older one.

    ![Install SQLcl](images/install-sqlcl.png)

2. Create the `tools` directory, copy the downloaded ZIP there, and extract it into that same directory. The archive creates the `sqlcl` subdirectory for you. Complete the steps for your operating system. Replace `sqlcl-YOUR_VERSION.zip` with the exact filename in your Downloads folder.

    macOS — open Terminal and run:

    ```bash
    <copy>
    mkdir -p "$HOME/tools"
    cp "$HOME/Downloads/sqlcl-YOUR_VERSION.zip" "$HOME/tools/sqlcl.zip"
    unzip "$HOME/tools/sqlcl.zip" -d "$HOME/tools"
    </copy>
    ```

    Windows — open Git Bash and run. Adjust the Downloads path if your browser uses another location:

    ```bash
    <copy>
    mkdir -p /c/Tools
    cp "$(cygpath -u "$USERPROFILE")/Downloads/sqlcl-YOUR_VERSION.zip" /c/Tools/sqlcl.zip
    unzip /c/Tools/sqlcl.zip -d /c/Tools
    </copy>
    ```

    If your organization blocks writing to `C:\Tools`, use an approved user-writable tools folder and substitute its actual path in every SQLcl command and the Lab 3 MCP entry. Use a fresh extraction directory; do not merge a new release into an existing installation.

3. Verify the executable directly:

    macOS:

    ```bash
    <copy>
    "$HOME/tools/sqlcl/bin/sql" -version
    "$HOME/tools/sqlcl/bin/sql" /nolog
    </copy>
    ```

    Windows Git Bash:

    ```bash
    <copy>
    /c/Tools/sqlcl/bin/sql.exe -version
    MSYS_NO_PATHCONV=1 /c/Tools/sqlcl/bin/sql.exe /nolog
    </copy>
    ```

    Git Bash can rewrite slash-prefixed arguments such as `/nolog` as paths. The command-scoped `MSYS_NO_PATHCONV=1` preserves this SQLcl argument; do not set it globally. Use `sql.exe` explicitly, rather than the Unix `sql` launcher. Once the `SQL>` prompt appears, enter SQLcl commands there, without Bash syntax. See the [Git for Windows notes on argument conversion](https://github.com/git-for-windows/build-extra/blob/main/ReleaseNotes.md) and [terminal compatibility FAQ](https://gitforwindows.org/faq.html).

    Use the actual executable supplied by your SQLcl distribution. Exit with `exit`. Record installed versions in your local workshop notes.

## Task 4: Verify the client checkpoint

1. Use the dedicated `vibe-agent-lab` project folder created in Task 1 or Task 2. This is the application workspace for the rest of the workshop; it is separate from the SQLcl installation in `tools/sqlcl`. Select this project and its local chat in the desktop client before sending prompts. Use the folder location you recorded earlier; there is no requirement to create a second project under your home directory.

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

    You can also open the generated README in Visual Studio Code using the desktop client's editor control. See optional Task 5 for editor setup.

## Task 5: Optional — Set up Visual Studio Code and the Codex extension

Visual Studio Code provides an editor for reviewing generated Python files, configuration, tests and changes. Neither VS Code nor its Codex extension is required to complete this workshop. The remaining labs continue in Codex desktop; some screenshots use VS Code for file review.

1. Download the installer for your operating system from [Visual Studio Code](https://code.visualstudio.com/download), follow the [official installation instructions](https://code.visualstudio.com/docs/setup/setup-overview), and launch the editor. If VS Code is already installed, use your existing installation.

2. Select **File → Open Folder** and open the same local `vibe-agent-lab` folder you created in Codex desktop. Use the actual path recorded in Task 1 or Task 2. Confirm that `README.md` appears in the Explorer. You do not need to create a second project or copy the files.

    ![VS Code](images/vs-code-readme.png)

3. If you also want to use Codex inside the editor, follow the installation link in the [official Codex IDE extension guide](https://learn.chatgpt.com/docs/codex/ide). Install the **Codex** extension published by **OpenAI**. You can skip this step and use VS Code only as an editor.

4. Open the **Codex** sidebar. If the icon is not visible, open the Command Palette with **Cmd+Shift+P** on macOS or **Ctrl+Shift+P** on Windows and run **Codex: Open Codex Sidebar**. Complete sign-in with your approved account if prompted. Keep the same local project folder open.

    ![Codex Extension](images/codex-extension.png)

    ![Chat with Codex in VS Code](images/vs-code-codex.png)

5. Return to the project's Codex desktop chat to continue with Lab 2. You can keep VS Code open for file review. If you later choose to run workshop prompts in the extension, verify the project folder, MCP tools and database identity in that client before using database tools; Lab 3 covers those checks. Avoid running simultaneous edits to the same files from both clients.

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
