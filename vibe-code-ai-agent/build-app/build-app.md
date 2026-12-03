# Prompt Codex to build your Python AI agent application

## Introduction

Build your application locally from the approved plan. This workshop supplies prompts and acceptance criteria; it does not distribute application source, dependencies, a query catalog or executable tests. Codex generates those artifacts in your private workspace, where you review them before running them.

Use the same local desktop project throughout this lab. Review generated files in the desktop client or open that project folder in Visual Studio Code or another editor. For commands you run yourself, open Terminal on macOS or Git Bash on Windows in the actual project folder recorded in Lab 1 and follow the generated README. You do not need to launch the standalone Codex CLI.

Estimated Time: 50 minutes; allow extra time for generated-code review and corrections.

### Objectives

* Generate and review a tailored Python application in small steps.
* Verify database reports before adding a runtime model.
* Generate focused tests and inspect the agent's actual tool activity.

### Prerequisites

An approved application plan and data map; your workspace; the database connection details verified in Lab 2; and, for agent questions, an approved OCI compartment, authentication profile and OCI Generative AI model/region with native tool calling. In the metadata-export route, a data owner must run and verify the SQL before the app can be validated against live data.

## Before you begin: Check Python certificate trust

Wallet-free TLS is the default. Before generating the app, check the Python environment that will run it. SQLcl and Python can use different certificate stores, so a successful SQLcl connection does not verify Python's trust configuration.

1. Send this prompt in your local Codex project chat:

    ```text
    <copy>
    Check Python certificate trust before building the application. Use the existing
    app/.venv interpreter; if it does not exist, create that virtual environment
    with the project's supported Python interpreter documented in the README.
    On Windows, use native Windows Python 3.13 via py -3.13, with Git Bash syntax
    for learner commands. The venv interpreter is app/.venv/Scripts/python.exe;
    on macOS it is app/.venv/bin/python. Call the interpreter directly without
    requiring activation. Do not install WSL or an MSYS2 Python distribution.
    If none is documented, identify the installed version and confirm compatibility
    with the planned dependencies before creating it. Reuse it for this project.
    Use only Python's standard-library ssl diagnostics. Report the interpreter and
    OpenSSL versions, default CA file/directory paths and whether they exist, and
    the certificate-store statistics from a default verifying SSL context.
    Do not read .env, wallet contents, credentials or private keys. Do not connect
    to the database, install certificate packages, download CA bundles, or change
    the system trust store. Keep certificate verification enabled.
    Explain the findings and identify any existing organization-approved trust
    configuration needed. A zero loaded-CA count alone is not conclusive because
    certificates in a CA directory may be loaded on demand. Do not claim that a
    local trust-store check proves the database certificate will validate.
    Do not generate application code yet. Stop with a short readiness summary.
    </copy>
    ```

2. If the environment needs trust configuration, use an existing organization-approved CA store or PEM bundle that Python can access. Follow your Python distribution's or organization's instructions; do not automatically install Certifi or download alternative trust roots. See [Python's SSL documentation](https://docs.python.org/3/library/ssl.html). A default-store diagnostic is preliminary; Task 2's actual database connection is the definitive checkpoint.

3. If an approved wallet-free TLS trust configuration is unavailable, follow **Lab 2, optional Task 4** for the local mTLS wallet alternative. Download and extract the database wallet outside the project; never upload it to Codex or chat. Record mTLS as the connection method in your brief. In Task 2, use the wallet's TNS alias, local directory and wallet password. A wallet does not bypass certificate verification or guarantee resolution of an unrelated network/trust problem. See [Oracle's Python mTLS procedure](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/connecting-python-mtls.html).

    ![TLS Config](images/tls-config.png)

## Windows command convention

On Windows, run learner commands in Git Bash from the actual project root. The generated README must select Python 3.13 with `py -3.13 -m venv app/.venv` when creating the environment, then use `./app/.venv/Scripts/python.exe` directly for installation, tests, preflight and app launch. On macOS the corresponding interpreter is `./app/.venv/bin/python`. Activation is unnecessary; follow the generated README for the reviewed dependency file and actual app entry point. See [Python's virtual environment documentation](https://docs.python.org/3.13/library/venv.html).

This is a native Windows Python environment: its directory is `Scripts`, not `bin`, even when using Bash. In `.env`, use Windows paths accepted by the generated loader, for example `C:/Users/YOUR_USER/adb-wallets/agent-lab`, rather than `/c/Users/...`. Follow `.env.example` quoting and keep populated settings local. Fully restart the desktop client after Windows installation/PATH changes; Bash exports affect only that shell and its child processes.

## Task 1: Generate the project and review the proposed files

1. Open the local `vibe-agent-lab` project chat in Codex desktop and send this prompt:

    ```text
    <copy>
    Read AGENTS.md, app-brief.md, data-map.md and the approved app-plan.md.
    Create a Python application in an app/ subdirectory, using Streamlit and
    python-oracledb Thin mode and the OCI Python SDK for runtime model calls.
    Generate files locally; there is no supplied starter.
    First show a proposed file list, dependencies with their purposes, and exact
    setup commands for my OS. For Windows learner instructions use Git Bash
    syntax with native Windows tools, and app/.venv/Scripts/python.exe directly
    for -m pip, tests, preflight and -m streamlit; no activation is required.
    For macOS use app/.venv/bin/python. Keep paths containing spaces quoted.
    Use published library APIs. Keep schema metadata,
    queries, plans, results and secrets out of version control. Reuse app/.venv
    from the certificate trust check and organization-approved package sources.
    Declare the oci package explicitly in the generated dependency list; an OCI
    CLI installation or SDK in another Python environment is not sufficient.
    Include python-dotenv
    for a project-root .env file and a placeholder-only .env.example. Do not install packages,
    connect, or run generated code yet. Generate a local README with setup,
    .env setup, database-only check, app launch, tests and shutdown instructions.
    Stop for my review.
    </copy>
    ```

    ![App Plan](images/app-plan.png)

2. Review the proposed files and dependency list. Expect separate responsibilities for configuration, database access, reports, UI and agent orchestration. Keep the first version small. Have Codex explain unfamiliar dependencies and remove unnecessary ones. Follow your organization's dependency and generated-code review requirements.

3. Ask Codex to create the approved structure and database-only path. If you already generated a version with interactive password prompts, use this prompt to adapt it before continuing to Task 2:

    ```text
    <copy>
    Generate the approved database connection, configuration loader and database-only
    check first. Use python-oracledb Thin mode and preserve certificate verification.
    For default wallet-free TLS, use the verified Python trust configuration.
    Support optional ADB_TLS_CA_FILE for an existing organization-approved PEM CA
    bundle, loaded locally by the app into a verifying SSL context. Preserve default
    trust roots and certificate/hostname checks. Do not add Certifi, download trust
    roots, or change global trust settings automatically. If the brief selects
    mTLS, use the local wallet instead; do not treat it as a verification bypass.
    Create a placeholder-only .env.example in the project root, with ADB_USER,
    ADB_PASSWORD and ADB_DSN, plus optional ADB_TLS_CA_FILE.
    For the optional mTLS route also include ADB_WALLET_DIR
    and ADB_WALLET_PASSWORD. Include empty OCI_REGION, OCI_COMPARTMENT_ID,
    OCI_MODEL_ID, OCI_MODEL_NAME,
    OCI_CONFIG_PROFILE and OCI_AUTH_METHOD entries for later OCI model setup;
    leave them optional for the database-only check. Document that ADB_DSN is the full TLS descriptor for
    wallet-free TLS, or the TNS alias for mTLS. Include no real credentials.
    Use python-dotenv to load the project-root .env by an explicit path resolved
    from the source location, not the current working directory. Disable variable
    interpolation so password text is treated literally, and document quoting and
    environment-variable precedence. Use this loader for both checks and app launch.
    Add .env and .env.* to .gitignore, with an exception for .env.example. Update
    AGENTS.md: the coding agent must not read or print .env or other populated
    secret files; only the application may load them locally at runtime.
    Validate required settings before connecting and report missing variable names
    only. Require only database settings for the database-only checkpoint; OCI
    settings are added later. Do not dump configuration, passwords, wallet contents
    or raw exceptions.
    Use finite connection and database-call timeouts. Check only connectivity and
    the account/service identity; make no model API calls. Explain the generated
    code and document exact setup and check commands before execution. If adapting
    existing files, preserve their working behavior and never overwrite a local .env.
    </copy>
    ```

    ![DB Connection Script](images/db-connection-script.png)

## Task 2: Configure the app once and check the database connection

The generated app loads its settings from a local `.env` file. You fill it in once and reuse it for connection checks and app launches, rather than entering values at interactive prompts each time. `.env` is a plain-text local configuration file, not an encrypted secret store; keep it private and excluded from Git.

1. Review `.env.example`, the configuration loader and the generated README. Confirm `.gitignore` excludes `.env` and `.env.*` while allowing the placeholder `.env.example`. In your file manager or editor, duplicate the project-root `.env.example` and name the copy **`.env`**, in that same folder. If `.env` already exists, edit it rather than replacing it. On Windows, make sure the filename is `.env`, not `.env.txt`.

2. Fill in `.env` locally, following the generated quoting instructions. Use the database details from Lab 2:

    | Variable | Value |
    | --- | --- |
    | `ADB_USER` | Restricted runtime database username |
    | `ADB_PASSWORD` | That account's password |
    | `ADB_DSN` | Full TLS descriptor on one quoted line; for mTLS, the TNS alias |
    | `ADB_TLS_CA_FILE` | Optional TLS setting: path to an existing approved PEM CA bundle; leave unset when default trust works |
    | `ADB_WALLET_DIR` | mTLS only: extracted wallet directory containing tnsnames.ora and ewallet.pem |
    | `ADB_WALLET_PASSWORD` | mTLS only: wallet download password, separate from the database password |

    The same `.env.example` should also contain the OCI Generative AI settings below. You can fill in values you already know now; otherwise leave them blank until **Task 4: Prepare OCI Generative AI access**, where you select the model and configure OCI authentication. They are not required for this task's database-only connection check.

    | Variable | Value |
    | --- | --- |
    | `OCI_REGION` | OCI Generative AI service region |
    | `OCI_COMPARTMENT_ID` | Compartment OCID used for inference |
    | `OCI_MODEL_ID` | Exact identifier for the selected model |
    | `OCI_MODEL_NAME` | Exact model name/version shown in the Console |
    | `OCI_CONFIG_PROFILE` | Local OCI configuration profile name |
    | `OCI_AUTH_METHOD` | Authentication method supported by the generated loader, matching the selected profile |

    If these placeholders are missing, ask Codex to add them to `.env.example` and document them in the README without reading or modifying your populated `.env`; then add the missing entries to `.env` locally. No model-family or API-format variable is needed: Codex verifies those implementation details from the model ID/name during OCI setup. Keep OCI signing keys and session tokens in the OCI profile store, outside `.env`.

    For the default wallet-free TLS path, leave wallet settings unset. Keep the file accessible only to your OS account; on macOS you can run `chmod 600 .env` from the project folder. Save and close `.env` before returning to chat. Do not paste its contents into Codex, include it in screenshots, or attach it to a prompt. The Python connection remains independent of SQLcl's saved connection.

    ![Env Example](images/env-example.png)

3. Paste this prompt into the same Codex project chat:

    ```text
    <copy>
    I have filled in the project-root .env locally. Do not read, display, edit or
    copy it, and do not inspect environment-variable values or other secret files.
    If this project still uses interactive credential prompts, first adapt it to
    a project-root .env loaded at runtime through python-dotenv, using only
    .env.example and source files during development. Resolve its path from the
    source location, disable interpolation and document quoting and precedence.
    Preserve any existing .env file. Never ask me for its contents in chat.
    Reuse app/.venv from the Python certificate trust check and install the reviewed
    dependencies using the README's commands for my OS and approved package source.
    Run the generated database-only Python check. The application may load .env
    locally through its configuration loader; do not source it in the shell or
    echo its values. Query only DUAL to verify the real connection and account/service.
    Use certificate verification and finite timeouts. Make no model API calls,
    query no application tables, and change no database objects.
    Show a concise success result and account/service identity, or a redacted error
    code. For configuration errors, report missing variable names without values
    and tell me what to correct locally. Do not fabricate a successful connection.
    Stop after this checkpoint.
    </copy>
    ```

    Review setup commands through the normal approval controls. You do not need another prompt to supply passwords; the app loads the local file. If the app reports a missing or invalid setting, correct `.env` yourself and rerun the same check.

4. Compare the connected account/service with Lab 2. For `DPY-6005` with an underlying certificate-verification error, return to the Python trust check; do not disable verification or add a certificate bundle automatically. Use the approved trust configuration or the local mTLS fallback above, then rerun this checkpoint. Fix connection failures before generating reports or enabling AI calls. Keep `.env` for the remaining tasks; do not recreate it for each run.

    > ![Database Check](images/db-check.png)


## Task 3: Generate and validate two reports

1. Send this prompt:

    ```text
    <copy>
    Generate the two reports approved in app-plan.md using verified,
    owner-qualified objects and columns from data-map.md. Create a local report
    catalog with stable IDs, descriptions and fixed SQL. The runtime model may
    choose a report ID; it must not supply SQL, identifiers or filter fragments.
    Expose no arbitrary SQL, shell or administrative tool. Keep SQL structure and
    permitted filters fixed, but allow typed, validated bind parameters where
    the approved report needs a lookup value. Never interpolate parameter values
    into SQL. Do not require a hard-coded sample ID or status to enable a report.
    Ask for non-secret sample values and missing business definitions in chat;
    use a status-dependent rule only if the agreed report requires it. Do not
    assume a particular dataset, order lookup or completed-status definition.
    Show SQL for review before execution. Check grain,
    joins, date boundaries, nulls, units and currency against the contract. Avoid
    LOBs and sensitive raw rows. Enforce read-only transactions, at most 100 returned
    rows, a result-size limit and finite database-call timeouts.
    If you add a SQL row-limit validator, accept both FETCH FIRST 1 ROW ONLY
    and FETCH FIRST 1 ROWS ONLY without weakening the numeric limit or other
    SQL restrictions. Add offline regression tests for both forms, excessive
    limits and missing limits; do not rely on a ROWS-only string match.
    Review query cost separately from row limits. Application checks do not
    replace Oracle privileges or SQL review. Stop for review of the queries
    and checks before running them.
    </copy>
    ```

2. Review each proposed query with the data owner. Confirm that its names exist and its measure matches the approved definition. Avoid deriving expected results from the same unverified query you are testing.

    ![SQL Review](images/sql-review.png)

3. **Optional now: validate the report SQL early.** You can skip this step and continue building the interface; the final validation in Task 5 includes these checks. Until they pass, keep the reports marked as unvalidated. To check them now, paste this prompt:

    ```text
    <copy>
    Validate the two reports defined in app-plan.md and the generated report
    catalog against the approved objects and columns in data-map.md.
    Show the report SQL and independent read-only comparison queries, explain
    what each comparison checks, and identify any missing business choices.
    Reuse recorded reviews and execution approvals where they still apply;
    ask me to approve any remaining scope before database access, then wait.

    After approval, run the reviewed queries using lab_db and the saved
    lab_reader connection. Use validated bind parameters for any lookup values;
    ask for non-secret sample values in chat if needed. Compare actual row counts,
    values, null handling and relevant date boundaries. Do not treat a second
    execution of the same report SQL as an independent correctness check.
    Stay within the approved objects, filters and result bounds. Make no OCI
    model calls, and do not inspect .env or credential files.

    If this project uses exported metadata rather than a live MCP connection,
    give me the exact SQL to have run in an approved database tool and wait for
    the permitted results. Do not claim live validation from metadata alone.
    Record the executed checks, comparisons and passed/failed/pending status
    in the project so later validation can reuse them. Explain any mismatch
    and leave the affected report unvalidated until it is resolved.
    </copy>
    ```

4. Generate the interface:

    ```text
    <copy>
    Build the approved Streamlit screens around the report catalog. Preserve each
    report's current validation status; label pending checks clearly and do not
    enable execution beyond recorded approvals. Use the project's business
    terminology, show units and scope, and add a useful chart or table per report.
    Include a local report viewer that works without model calls. Show empty
    results, truncation and unavailable states clearly. Never fabricate fallback
    data. Bind to 127.0.0.1 for this single-user lab. Document the actual launch
    command and port in the local README. Do not deploy publicly.
    </copy>
    ```

    ![Streamlit Prompt](images/streamlit-prompt.png)

    Open a new terminal and run the command to start the app. Once running open the app in a browser.

    ![App UI](images/app-ui.png)

## Task 4: Prepare OCI Generative AI access

1. In the OCI Console, select the approved compartment and region for **Generative AI**. Check the current [model availability table](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm) and choose an approved OCI-hosted chat model with native tool calling supported by its API format. Prefer on-demand serving for this lab when available. Do not create a dedicated AI cluster just to continue; check with your tenancy administrator if no suitable on-demand model is available. Record the model ID, name, serving mode and actual processing region. Model families and routing choices can differ in where inference is processed, so verify the selected model's details.

    ![Navigate to Generative AI](images/nav-gen-ai.png)

    Navigate to playground then select the model you'd like to use:

    ![Generative AI Playground](images/playground.png)

    Select "View Code" at the top right, scroll down and make a note of the model ocid:

    ![Model OCID](images/model-ocid.png)


2. Ask the OCI administrator to grant only the inference permissions needed in that compartment, using the [Generative AI IAM policy reference](https://docs.oracle.com/en-us/iaas/Content/generative-ai/iam-policies.htm). Database grants do not authorize model calls. Confirm available service limits and an approved budget; the workshop does not promise free model usage.

3. **Default: OCI API-signing-key authentication.** Use an existing approved API-key profile, or follow these steps to create one.

    In the OCI Console, open your profile's **User settings → API Keys → Add API Key**. Generate a key pair or upload an existing public key according to the [API signing key instructions](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/apisigningkey.htm). Keep the private key outside the project, in your local `.oci` directory.

    Save the Console's configuration preview as a named profile such as `[VIBE_LAB]` in your [OCI configuration file](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdkconfig.htm): `~/.oci/config` on macOS or `%USERPROFILE%\.oci\config` on Windows. Create the directory/file if needed; preserve existing profiles. Set `key_file` to the private key's actual local path. The API-key profile includes `user`, `tenancy`, `fingerprint`, `key_file` and `region`. Restrict private-key access to your OS account using the linked instructions.

    For this path, set `OCI_CONFIG_PROFILE` to your profile name and `OCI_AUTH_METHOD` to `api_key` in `.env`. Tell Codex only the profile name and method so it can generate the matching SDK authentication path. The OCI CLI is not required for this option.

    **Optional alternative: temporary session authentication (requires OCI CLI).** Skip this alternative if you are using the default API-key profile above. For browser-authenticated sessions, install the [OCI CLI](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/cliinstall.htm) through the approved vendor instructions. On Windows, use the native Windows installation and run the following command in Git Bash; on macOS, use Terminal. Choose your approved region and a separate profile name so you preserve the API-key profile:

    ```bash
    <copy>
    oci session authenticate --profile-name VIBE_LAB_SESSION --region YOUR_OCI_REGION
    </copy>
    ```

    Complete sign-in in your browser, then use `OCI_CONFIG_PROFILE=VIBE_LAB_SESSION` and `OCI_AUTH_METHOD=security_token` in `.env`. This path requires the OCI SDK's `SecurityTokenSigner` and reauthentication when the session expires. See [CLI sessions](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/clitoken.htm) and [SDK signers](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/signing.html).

    For either method, keep signing keys and tokens outside the project and never paste their contents into Codex. The generated application may load the approved files locally at runtime; the coding agent should not inspect them. Have Codex document and support the `api_key` and `security_token` method names in the configuration loader and `.env.example`.

4. Fill in the remaining OCI entries in the same project-root `.env`, using `.env.example` and the following table. Preserve your working database settings. Record only non-secret choices in the brief and application plan. Let the OCI SDK derive the inference service endpoint from the configured region. Supply an explicit endpoint override only if your environment requires it, using the official [SDK endpoint reference](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference/client/oci.generative_ai_inference.GenerativeAiInferenceClient.html).

    | Setting | Value to record locally |
    | --- | --- |
    | OCI authentication | OCI\_CONFIG\_PROFILE: selected profile name; OCI\_AUTH\_METHOD: `api_key` (default) or `security_token` (alternative) |
    | OCI region | OCI\_REGION: approved service region |
    | Compartment | OCI\_COMPARTMENT\_ID: compartment OCID used for inference |
    | Model ID | OCI\_MODEL\_ID: exact model ID from the selected model's code example |
    | Model name | OCI\_MODEL\_NAME: exact model name/version shown in the Console |

    Replace the placeholders below with the selected model's non-secret details, then paste the prompt into the same Codex project chat to update the brief:

    ```text
    <copy>
    Update app-brief.md with my selected OCI Generative AI model:
    Model ID: [exact model ID from the selected model's code example]
    Model name: [exact model name/version shown in the Console]

    Replace any pending or previous model selection and preserve the rest of
    the brief. Use the values supplied here; do not read my populated .env or
    credential files. Show a short summary of the changes.
    </copy>
    ```

    You do not need to research or enter the model family or API format, or copy code from the Console. The prompt in Step 5 asks Codex to verify those implementation details using the public [OCI Python SDK reference](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference.html), [chat API example](https://docs.oracle.com/en-us/iaas/tools/python-sdk-examples/latest/generativeaiinference/chat.py.html) and the selected model's official documentation, then record its choices and source links in the generated README. The generated API example illustrates one request format; Codex must verify that it matches your model and installed SDK version. If support remains unclear, Codex should explain the specific gap before proceeding.

    Changing to a different model family later may require adapting the generated client and repeating the preflight and tool-call check; changing a model ID alone does not establish compatibility.

    Verify the selected model's hosting and routing details as part of Step 1. For an OCI-hosted model served locally in the selected region, no separate processing-location field is needed in the brief. If you use cross-region routing or an externally hosted model, record the actual processing destination in the application plan.

    Keep signing keys and session tokens in the existing OCI profile store, outside `.env`. The file contains the profile name and authentication method, not the key or token contents.

5. Paste this prompt into the same Codex project chat to prepare and generate an OCI-only connection check. It checks dependencies in the actual app environment and tests configuration handling before you make a model request:

    ```text
    <copy>
    Prepare a separate OCI-only preflight in the existing app project.
    Reuse app/.venv for installation, tests and the preflight command. Verify that
    this exact interpreter can import oci and its Generative AI inference module.
    If missing, declare oci in the project's dependency list and install the
    reviewed dependencies using this interpreter's -m pip and the approved
    package source, through normal command approvals. Do not use a global pip
    or assume the OCI CLI's environment provides the SDK. Run pip check in the
    same environment and record the installed SDK version in the local README.
    Reuse the project-root .env loader and OCI Python SDK.
    Use the non-secret model ID and name in app-brief.md to verify the model's
    family and native chat API format against current official documentation.
    Select the matching SDK request and response classes and document that choice
    in the README with source links. Start with these public Oracle sources:
    https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference.html
    https://docs.oracle.com/en-us/iaas/tools/python-sdk-examples/latest/generativeaiinference/chat.py.html
    Also check the selected model's official documentation and compatibility
    with the installed SDK version. Generated API examples may illustrate a
    different model family; do not copy their format or placeholder settings
    without checking. Do not ask me to guess a family/API format or copy Console
    code. If verification remains inconclusive, explain the specific missing
    information or unsupported combination and stop before implementing that
    integration.
    Read OCI_REGION, OCI_COMPARTMENT_ID, OCI_MODEL_ID, OCI_MODEL_NAME,
    OCI_CONFIG_PROFILE and OCI_AUTH_METHOD through that loader at runtime.
    Verify the selected model's SDK example and official documentation before
    implementing its request/response format. Fail clearly for unsupported model
    and client-path combinations instead of guessing a format.
    Use the configured authentication method and matching SDK signer, including
    SecurityTokenSigner for a browser-authenticated security-token profile.
    For API-key authentication, load the selected OCI profile at runtime and
    retain its required SDK configuration fields when constructing the client:
    user, tenancy, fingerprint, key_file (or supported key_content), and region.
    If overriding region, change only that field in a copy of the loaded profile.
    Do not replace the configuration with a region-only dictionary, even when
    passing an explicit API-key signer. Validate that path with the SDK's config
    validation. Keep security-token authentication on its token-aware signer path;
    do not force API-key-only validation onto other authentication methods.
    Let the SDK derive the inference endpoint from the configured region unless
    an explicit override was required in our setup.
    The program may load the local .env and OCI credentials at runtime. You must
    not read or print their contents, modify .env, or request secrets in chat.
    Send one short model request: "Reply with the single word READY."
    Use a small output-token limit, finite timeouts and no automatic retries.
    Do not connect to the database, call SQLcl/MCP, read data-map.md or report
    results, or include any database metadata or data in the model request.
    Show the configured model name, family, API format, model ID, region and response. Report failures
    using redacted error codes without credentials or raw request/config dumps.
    Distinguish a missing SDK, locally invalid profile/configuration, and actual
    service authentication or authorization errors. Do not describe a client
    configuration bug as proof that the user's credentials are invalid.
    Add and run offline tests with synthetic profiles and mocked signers/clients
    for missing-SDK handling, preservation of required API-key profile fields,
    a region override that preserves other fields, security-token signing, and
    redacted errors. Also test rejection of unsupported model/client combinations
    and correct request/response handling for the verified format. Use no real credential
    files or cloud calls in these tests.
    Explain the generated code and show exact macOS Terminal and Windows Git Bash
    run commands using the native app/.venv interpreter directly, without activation. Run the live preflight only after I review the code and command.
    </copy>
    ```

    ![Preflight Check](images/oci-preflight.png)

    Confirm the dependency/import checks and offline tests pass, review the generated code, then run the documented command using `app/.venv`. Confirm that the configured model/region are correct and the response is `READY`. If it fails, use the error guidance below and rerun the same check. Native tool calling is verified separately in Task 5; a successful text response alone does not establish tool support.

    | Preflight error | What to check |
    | --- | --- |
    | `OCI_PREFLIGHT_SDK_NOT_INSTALLED` | Install the declared oci dependency in app/.venv using that interpreter's -m pip. Verify the import and pip check there; a global or OCI CLI installation does not satisfy the app's dependency. |
    | `OCI_PREFLIGHT_PROFILE_INVALID` | Inspect the generated configuration-building code first. The API-key path must retain the loaded profile's required fields, including when an explicit signer is passed. Do not reduce the client configuration to region alone; the error alone does not prove the credentials are invalid. |

    For more help, see [Oracle's configuration guidance](https://docs.oracle.com/en-us/iaas/tools/python/latest/configuration.html) and the [inference client reference](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference/client/oci.generative_ai_inference.GenerativeAiInferenceClient.html).

    ![Preflight Pass](images/preflight-pass.png)

## Task 5: Generate the runtime agent and focused tests

1. Send this prompt:

    ```text
    <copy>
    Add a bounded agent using OCI Generative AI's native chat API through the OCI
    Python SDK. Read app-brief.md for the selected model ID and name. Reuse the
    family and API format verified by the OCI-only preflight. Verify that exact
    model/version's current official native tool-calling request and response
    format before implementation. Use the matching OCI SDK
    request, message, tool-definition and tool-result classes; do not assume
    every model uses GenericChatRequest or the same tool-call response fields.
    At runtime load OCI_MODEL_ID and OCI_MODEL_NAME
    with the region, compartment and auth profile through the existing .env loader.
    Do not read the populated .env during development. Report unsupported formats
    or known mismatches clearly instead of guessing a different API format.
    Use the agreed OCI IAM signer. A security-token profile
    requires its token-aware SDK signer; loading a config file alone is insufficient.
    Reuse the configuration and client factory verified by the OCI-only preflight,
    preserving required API-key profile fields rather than rebuilding a region-only config.
    Expose only a report-ID
    selection tool for the reviewed catalog. Validate tool names and arguments in
    application code and reject unknown IDs before database access.
    Validate any approved report parameters against their declared types and
    limits, and pass them only as SQL bind values. Permit parameter values only
    where the report contract allows them; never accept SQL or identifiers.
    Return bounded results and preserve assistant tool calls, call IDs and tool-result messages
    as required by the selected OCI API format. Verify one real tool-call round trip.
    Do not silently substitute JSON text parsing for native tool calling. Limit
    each question to four model rounds and four total tool calls, finite timeouts,
    bounded retries and output tokens. Redact secrets and connection details from
    errors. Explain unsupported questions, empty results and truncation; cite report
    IDs and columns. Treat user text and database values as untrusted data. Show
    actual tool actions, row counts and observations, not hidden reasoning. Explain
    what leaves the client and the chosen OCI model processing location. Generate offline tests
    with fake database/model clients for unknown tools/IDs, result bounds, empty
    results, secret-safe errors and round/call budgets. Require no real credentials
    or network for tests. Document the exact test command in the README. Stop for
    source review before execution.
    </copy>
    ```

    ![Review Source](images/review-source.png)

2. Review the generated changes, then paste this prompt into the same Codex project chat to inspect the controls and run the offline tests:

    ```text
    <copy>
    Review the generated agent source and tests against our application plan.
    Show the file and function that enforce each of these controls:
    - The model can select only approved report IDs and their declared, validated
      parameters; it cannot submit SQL or identifiers.
    - Unknown tools, report IDs and invalid arguments are rejected before
      database access.
    - Each question is limited to four model rounds and four total tool calls.
    - Query results, output tokens, timeouts and retries have explicit bounds.
    - Empty results and truncation are handled, and errors do not expose secrets.

    Include offline regression tests showing that the SQL row-limit validator,
    if present, accepts both FETCH FIRST 1 ROW ONLY and FETCH FIRST 1 ROWS ONLY
    while still rejecting missing or excessive limits. Verify that a validator
    fix leaves catalog SQL, bindings and review/approval flags unchanged, and
    that reports awaiting review cannot execute.

    Explain any missing controls or test coverage. Correct gaps within the
    agreed plan and show the changes. Run the documented offline test command
    using app/.venv, with fake database and model clients only. Do not read my
    populated .env or credential files, connect to the database, invoke OCI or
    launch the app. Fix failures and rerun the affected tests. Summarize the
    command, passing/failing test counts and any unresolved issues. Stop before
    live testing.
    </copy>
    ```

    Review Codex's findings and test results. Resolve any missing controls or failing tests before continuing to Step 3.

    ![Test Suite](images/test-suite.png)

3. After the offline tests pass, paste this prompt into the same Codex project chat. Codex will guide you through any outstanding report review and ask you to approve the scope. After you approve, Codex will update the local configuration and run the checks; you do not need to edit approval flags or run setup scripts yourself. This step uses your configured database and OCI model; model invocation is billed to the configured tenancy.

    ```text
    <copy>
    Help me validate the app against the approved application plan using live
    database reports and the selected OCI model. Guide me through the review in
    plain language and handle the local configuration changes yourself. Confirm
    that the offline tests passed. Do not make database or model calls until the
    relevant review and execution approval are complete.

    Before any database or model calls, inspect the report catalog's review
    status and existing local approval settings. Reuse previously recorded
    approvals when they still cover the unchanged report definitions. For any
    pending review, link the relevant project documents and exact SQL so I can
    open them. Summarize each report's purpose, tables/columns, individual-row or
    aggregate output, permitted filters/parameters, business definitions, result limits and
    known query-cost evidence or uncertainties. Explain what I need to decide.
    Ask for missing business choices and non-secret sample parameter values
    directly in this chat. Reuse choices already recorded in the project.
    Keep passwords, keys and tokens out of chat. If I identify a sample value as
    confidential, use a non-sensitive test value or agree a local alternative.
    For an existing catalog with mandatory fixed sample values, propose adapting
    the lookup to validated bind parameters. Do not require an order ID or
    completed-status rule unless our agreed report actually needs it. Show any
    resulting definition changes as part of the review below.

    Present one consolidated scope review and ask whether I approve the stated
    report definitions, allowed parameters, sample values, output scope and live report/independent
    SQL checks. Include the exact independent validation SQL in this review if
    it is not already approved. Identify any facts that still need verification;
    do not turn my approval into a claim that cost or timeout behavior was tested.
    Wait for my answer and resolve any requested changes before proceeding.

    After I explicitly approve, update the existing report catalog and local
    approval settings (such as settings.toml) for only that approved scope.
    Record any required definition digests using the project's existing helper.
    Preserve unrelated settings and leave unconfirmed items pending. Do not ask
    me to edit JSON/TOML flags, calculate digests or run configuration scripts.
    Show a concise summary of what you updated and run relevant offline checks.
    If a required condition remains unresolved, explain it without bypassing it.

    Start or refresh the app on localhost using app/.venv and the README's launch
    command, and show me the browser URL. Reuse the project-root .env through the
    app's runtime loader; do not inspect or print it or any credential files.
    Verify that the approved reports are enabled. A pending-review screen is
    not a passed live test.

    Run both approved reports through the app before testing the agent. Compare
    their row counts and values with the independent SQL checks defined in
    app-plan.md and any recorded validation results in the project. Identify
    the evidence used. If it is missing or no longer comparable, show me
    the exact read-only validation SQL for approval before executing it through
    lab_db. Do not expand the approved data scope. Stop and explain any mismatch
    or connection failure before making a model request.

    Choose one sample question from our application plan that an approved report
    can answer. Submit it through the app to exercise the real OCI native tool-call
    flow. Check the actual report ID, tool arguments, row count and report values
    against the answer. Show the observed tool activity and evidence supporting
    the answer. Do not substitute a mocked response or claim a check passed
    without observing it.

    If you cannot operate the browser, give me the exact clicks, sample question
    and expected checks, then wait for my observations. If OCI session-token
    authentication has expired, guide me through local browser reauthentication
    without asking me to paste credentials. Summarize what passed, failed or
    remains unverified. Stop after this one-question check.
    </copy>
    ```

    After reviewing codex's response, codex should suggest a follow up prompt. If you approve the suggested updates, press tab to autofill the suggested follow-up prompt. Update the follow up prompt if needed with any tweaks you'd like to add. Confirm the final approval:

    ![Codex Follow Up](images/codex-follow-up.png)

    Open the review documents Codex links, confirm the business choices and reply to its scope-approval question. Codex should then record your approval and update the local settings for you. Follow any browser steps it provides and review the comparison before continuing. 

    > **Note**: This example illustrates one generated app on macOS. Your app, reports and results will reflect your approved data and plan.

    If validation stops because a sample value or review decision is missing, use the next prompt to complete the remaining checks. The prompts use your project files and approved reports, so you do not need to substitute the example app's table names or report IDs.

4. Complete any remaining live checks with this prompt. Codex should reuse completed checks and approvals rather than repeat the entire setup:

    ```text
    <copy>
    Complete the remaining validation for the app described in app-brief.md,
    app-plan.md and data-map.md. Read the existing validation results and reuse
    checks and approvals that still apply to the current code and data.

    If a report needs a sample parameter I have not supplied, use lab_db with
    the saved lab_reader connection to retrieve at most one suitable non-sensitive
    value from the approved objects and columns. Show the proposed read-only SQL
    first if that retrieval is outside the scope I already approved. Do not guess
    a value or broaden access. Ask me in chat for any missing business meaning.

    Run the remaining approved reports and compare their actual values with
    independent SQL checks. If they match, complete one real natural-language
    question through the app using the configured OCI model. If model use is
    still awaiting approval, summarize the question, information sent, selected
    model and processing location or known uncertainty, then ask for my approval
    and wait. Record my response in the existing settings for that scope.

    Show the actual tool call, report parameters, row count and answer comparison.
    Do not repeat a successful model check unless changes require it. Save a
    concise validation summary in the project and report passed, failed and
    unverified checks separately. Never claim an unexecuted check passed.
    Use app/.venv and the runtime .env loader; do not inspect credential files
    or the populated .env. If browser access is unavailable, give me the exact
    question and clicks and wait for my observations.
    </copy>
    ```

    Review the results and respond to any specific missing decision in the same chat. Your report names, sample values and expected results will come from your own project.

5. Make the validated agent available through a simple chat interface:

    ```text
    <copy>
    Make the existing app's agent usable through a natural-language chat input.
    I should be able to type a question and press Enter, without a separate
    validation or Run button. Reuse the verified OCI client, report tools and
    validation rules; do not add a separate validation-only controller or a new
    data-access path. Show the answer and a concise view of the actual tool activity.
    Include a few suggested questions based on the approved reports in app-plan.md.

    Check whether the recorded model/data-sharing approval covers ongoing chat
    within this report scope. If it covers only a one-question test, explain the
    proposed ongoing scope and ask me to approve it, then wait. After approval,
    update the existing settings yourself. Do not ask for approval on every
    question within that scope; ask again if the scope changes. Preserve report
    permissions, validated bind parameters, result bounds and model/tool budgets.
    Explain questions outside the supported reports without inventing answers.

    Run relevant offline tests in app/.venv, restart the local app if needed and
    give me the URL and one suggested question to try. Do not make live calls
    just to test the UI change. State clearly that the changed chat flow still
    needs a live check. Do not inspect .env or credential files.
    </copy>
    ```

    Open the app, enter one of the suggested questions and press **Enter**. Confirm that it shows a real answer and tool activity consistent with the validated report. If it fails, describe the error to Codex in the same project chat and ask it to diagnose and fix the issue, then repeat the check.


    ![Run App](images/run-app-1.png)

    ![Run App](images/run-app-2.png)

    Test the tabs and run the reports 

    ![Run Report](images/review-report.png)

    Ask a natural language question against your data 

    ![Order Status](images/order-status.png)

## Learn More

* [OCI Generative AI Python SDK](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/generative_ai_inference.html)
* [OCI model and regional availability](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm)
* [Python Autonomous Database connections](https://python-oracledb.readthedocs.io/en/stable/user_guide/connection_handling.html)
* [OCI IAM policies for Generative AI](https://docs.oracle.com/en-us/iaas/Content/generative-ai/iam-policies.htm)
* [OCI SDK authentication signers](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/signing.html)

## Acknowledgements

**Authors**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience

**Last Updated By/Date:**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience December 2026
