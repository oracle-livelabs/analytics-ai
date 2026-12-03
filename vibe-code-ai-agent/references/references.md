# References and publication checklist

## Introduction

Use the official references when rehearsing or updating a workshop release. Product names, installers, UI labels, Java requirements, account eligibility and MCP configuration can change.

Estimated Time: 10 minutes for reference review; allow additional time for both platform rehearsals.

### Objectives

* Keep setup guidance linked to current official sources.
* Rehearse schema adaptation and capture genuine screenshots.
* Distinguish offline checks from live acceptance evidence.

## Official sources

Documentation reviewed November 6, 2026. Reverify before publication.

| Topic | Primary reference | Workshop use |
| --- | --- | --- |
| Desktop experience | [OpenAI desktop guide](https://learn.chatgpt.com/docs/app) | Current download and local project entry points |
| Windows | [OpenAI Windows guide](https://learn.chatgpt.com/docs/windows/windows-app) | Native Windows setup |
| Windows shell | [Git for Windows](https://gitforwindows.org/), [FAQ](https://gitforwindows.org/faq.html), [release notes](https://github.com/git-for-windows/build-extra/blob/main/ReleaseNotes.md) | Git Bash with native Windows executables; slash-argument conversion and terminal compatibility |
| Path conversion | [MSYS2 filesystem paths](https://www.msys2.org/docs/filesystem-paths/) | Bash versus native paths; conversion when launching Windows executables |
| Python environments | [Python 3.13 venv](https://docs.python.org/3.13/library/venv.html) | Native Windows Scripts/python.exe; direct interpreter invocation without activation |
| Local Codex projects | [Desktop guide](https://learn.chatgpt.com/docs/app) | Project selection, local execution and sign-in |
| MCP configuration | [OpenAI MCP guide](https://learn.chatgpt.com/docs/extend/mcp) | Desktop STDIO setup, shared configuration, tools and timeouts |
| SQLcl prerequisites | [Original MCP prerequisites](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.2/sqcug/preparing-your-environment.html) | MCP introduced in 25.2; release-specific Java verification needed |
| SQLcl launch | [Oracle MCP launch](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/starting-and-managing-sqlcl-mcp-server.html) | Local SQLcl process with `-mcp` |
| SQLcl tools | [Oracle MCP tools](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/sqlcl-mcp-server-tools.html) | Tool names and capabilities |
| Saved connections | [Oracle MCP connections](https://docs.oracle.com/en/database/oracle/sql-developer-vscode/26.3/sqdnx/configuring-database-connections.html) | Saved password and connection store |
| Wallet-free connection | [Oracle SQLcl TLS](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/connect-sqlcl-tls.html) | TLS descriptor without a wallet |
| User provisioning | [Oracle database users](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/manage-users-create.html) | Participant creates a restricted user with authorized administrative access |
| Wallet connection | [Oracle SQLcl mTLS](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/connect-sqlcl.html) | SQLcl cloud configuration and wallet ZIP |
| Python connection | [python-oracledb connection guide](https://python-oracledb.readthedocs.io/en/stable/user_guide/connection_handling.html) | Thin mode TLS and mTLS connection arguments |
| Runtime model | [OCI Generative AI SDK](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference.html) | Native chat and tool request/response classes |
| Model capability | [GenericChatRequest](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference/models/oci.generative_ai_inference.models.GenericChatRequest.html) | Tool definitions for compatible model families; check the chosen family |
| Region and hosting | [OCI model availability](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm) | Approved model, serving mode and processing region |
| Runtime permissions | [OCI Generative AI IAM](https://docs.oracle.com/en-us/iaas/Content/generative-ai/iam-policies.htm) | Scoped inference access |
| Local authentication | [OCI CLI sessions](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/clitoken.htm), [SDK signers](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/signing.html) | Local authentication profile and matching SDK signer |

## Images and screenshot capture plan

All current SVGs are original instructional illustrations, explicitly labeled inside the image. They show actions and boundaries rather than imitating a vendor UI. They contain no real accounts or application data. The file dimensions are at most 1200 × 720 pixels.

Genuine screenshots from the isolated Mac rehearsal appear beside selected tasks. Remaining italic screenshot placeholders identify captures still needed; they are not mock product images. Screenshots show one example project, while the prompts remain reusable across approved schemas.

For a publication-ready screenshot edition, capture the following on a clean supported Mac and Windows machine. Use genuine screenshots from the tested releases, redact locally, keep each dimension at or below 1280 pixels, record product versions/date, and insert the image beside the corresponding task. Do not relabel the current illustrations as screenshots.

| Lab/task | Screenshot to capture | Verify/redact |
| --- | --- | --- |
| Lab 1 Mac | Official download, installer, sign-in landing and selected local project | Verify hardware requirements; redact account and home path |
| Lab 1 Windows | Git for Windows installation, Git Bash version checks, desktop installation and local project | Verify native Python 3.13/JDK/SQLcl; redact account/path |
| Lab 2 | OCI Database connection page and successful saved reconnect | Capture restricted-user creation and TLS/mTLS selection; redact database identifiers, wallet location and credentials |
| Lab 3 | MCP server entry, active tools and identity result | Use a disposable sanitized connection |
| Lab 4 | Metadata-only discovery and completed data map | Use approved metadata |
| Lab 5 | Reviewed plan and two report definitions | Use sanitized business terminology |
| Lab 6 | Reports, answer and real tool activity | Show only approved aggregate outputs |
| Lab 7 | Acceptance evidence and disconnect | No identifying information or secrets |

## Recorded QA evidence

The November 6, 2026 isolated Mac rehearsal used Codex CLI 0.167.0, SQLcl 26.1.2, Java 17.0.12, Python 3.13.5, python-oracledb 26.1.0, OCI SDK 2.190.0 and Streamlit 1.67.0. Python used a virtual environment on an existing installation; Java and SQLcl were temporary copies. This was a functional rehearsal, not a fresh operating-system installation test.

Verified: saved SQLcl reconnect in a fresh process; actual MCP tool discovery and scoped metadata; Codex-generated project instructions, data map and plan; ten offline app tests; OCI text inference and a native tool-call/result round trip with Llama 4 Scout in Chicago; direct Python wallet connection; and two fixed aggregate reports matching independently written SQL and total counts; and a browser question answered through a real report tool call with matching evidence. Model availability is specific to that rehearsal and must be checked again for each environment.

The rehearsal ended by logging out the isolated Codex profile, terminating the temporary OCI session, stopping QA-owned processes and removing the temporary tools, wallet copy and generated app. Metadata checks (size, modification time and inode) for the normal Codex/OCI configuration, shell startup files and SQLcl store directory were unchanged. The original local wallet remains excluded from Git.

SQLcl releases advertise different tool names. The tested release used underscore names such as `sql_run`. Its schema-information response did not establish nullability or constraints reliably; confirm those facts with bounded, owner/object-filtered dictionary queries. Keep all private logs, credentials, generated application files and dependency locks outside the workshop.

The wallet-free TLS route and participant-led user provisioning were added after that rehearsal. Validate both before publication, including saved SQLcl reconnect and the independent Python TLS connection.

## Windows Git Bash QA — not yet performed

The Windows shell instructions were revised on December 3, 2026. Documentation and static checks do not establish runtime compatibility. The recorded Mac rehearsal above does not validate this route. All items below remain unverified until a Windows reviewer records observed results and exact Windows, Git for Windows, terminal, Python, JDK, SQLcl and desktop-client versions in private QA notes.

* On a clean supported Windows machine, install Git for Windows, native Python 3.13 and the selected SQLcl release's supported Windows JDK. Reopen Git Bash; verify executable discovery and SQLcl ZIP extraction, including the approved user-writable alternative to C:\Tools.
* Verify sql.exe -version and the command-scoped /nolog conversion workaround. Test SQLcl editing, hidden password entry, exit and Ctrl+C in the chosen Git Bash terminal. Record whether a terminal workaround is needed; test it before documenting it as supported.
* Save the approved TLS connection and reconnect in a fresh SQLcl process. Repeat the optional mTLS route. Confirm native wallet paths and the intended Windows profile/store, without exposing credentials.
* Fully restart the desktop client and register the native sql.exe -mcp directly. Verify Java discovery, MCP handshake, saved reconnect and approved identity without depending on a Git Bash export or terminal wrapper.
* Create app/.venv with py -3.13. Install the reviewed native Windows dependencies; run pip check and generated offline tests with Scripts/python.exe directly. Test a project path containing spaces, certificate trust, native .env paths and the actual local Streamlit launch, browser access, Ctrl+C shutdown and restart.
* Verify the runtime database connection, two independent SQL comparisons, approved OCI profile discovery and native tool calling. If teaching the optional OCI CLI session route, test its Windows installation, browser authentication and renewal/expiry too.
* Capture genuine Windows screenshots and exercise the troubleshooting guidance. Mark each item passed, failed, unverified or not applicable; do not publish this route as tested until the applicable checks pass.

## Publication gates

* Run the repository Markdown validator and check manifest targets, local links, prompt fences, copy tags and SVG dimensions. Confirm that no application source, executable tests or dependency manifests are included in the distributed workshop.
* Preview the tenancy launcher through HTTP with the Oracle CDN available; check image sizing, task navigation and copy buttons.
* Rehearse desktop installation and sign-in, local project creation, SQLcl startup and saved reconnect for TLS and mTLS on both operating systems. Record exact versions and installer requirements.
* Verify Settings → MCP servers registration, restart, tool discovery and cleanup in the desktop client on both platforms. The earlier CLI rehearsal does not validate this desktop workflow.
* Run against at least two different approved schemas, including one cross-schema view-only account. Confirm no hardcoded schema object names remain in reusable files.
* Confirm the direct Python connection and two report SQL reports before enabling API calls.
* Verify OCI IAM access, the selected SDK signer, model/region availability, a harmless OCI-only inference call, and a real native tool-call round trip. Test temporary-session expiry. Verify that runtime requests use the approved OCI endpoint.
* Run Lab 7 with a real approved model and database, checking answer accuracy, empty results, injection, errors and limits.
* Have learners record tested dependency versions locally. Do not add generated application code, executable tests or dependency locks to the distributed workshop without the applicable publication review.
* Capture and review the genuine screenshots above. Review acknowledgements, help routing and workshop title with the publishing owner.
* Review the remaining setup/configuration snippets and standard LiveLabs launcher under the current publication rules. A prompt-led format does not itself establish a policy exemption. Keep the confidential internal policy out of the public workshop.

## Acknowledgements

**Authors**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience

**Last Updated By/Date:**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience December 2026
