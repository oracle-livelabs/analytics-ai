# Accelerate Application Development on Autonomous AI Database using Codex

## Introduction

Build an application around the data you already have. You will give Codex a narrowly scoped Oracle connection, inspect the actual tables and fields, approve a plan, and iteratively create a local Python app. Your final app will answer business questions by choosing approved database reports and explaining the observed results.

Estimated Workshop Time: 3 hours 15 minutes, plus prerequisite installation, account provisioning and any access approvals.

![Workshop flow from client installation to a tailored Python agent](images/workshop-flow.svg)

### Objectives

* Install ChatGPT and a local Codex development environment on Windows or macOS.
* Connect the Oracle SQLcl MCP server to your Autonomous AI Database.
* Discover metadata without assuming a particular schema.
* Turn a business question into a reviewed application plan and report catalog.
* Build, test and run a Python UI with a real, bounded tool-calling agent.

### Prerequisites

* A supported Windows or Mac client, permission to install software, and internet access. Use Git Bash on Windows with native Windows Python 3.13, Java and SQLcl; use Terminal on macOS. WSL is not required.
* An organization-approved ChatGPT/Codex account with access enabled. Check current account eligibility; this workshop makes no free-access guarantee.
* An existing development or UAT Autonomous AI Database with approved non-production tables or views and a working network route from your client. Do not use production data or tables for this workshop. If you have only one copy of your dataset, create a separate development/UAT copy before starting and retain the original to protect against accidental data loss. Mask sensitive data in the copy as needed; a copy of production data still needs sanitization and approval before use. To create the lab user yourself, use authorized administrative access; otherwise arrange provisioning with your database administrator. A private endpoint requires an approved VPN or other private route.
* Permission to send the selected metadata and aggregate results from the approved development/UAT dataset to the chosen AI service.
* For the final app: an OCI compartment with permission to call OCI Generative AI, an approved OCI model/region with native tool calling, available service budget, and an approved local OCI authentication profile. Lab 6 covers setup. The local report viewer and database check can run without model calls.
* The desktop client with local Codex project access, Python 3.11 or later, and a supported JDK/SQLcl combination. Lab 1 covers installation; the standalone Codex CLI is not required.

## Task 1: Preview what you will build

1. Preview the example application below. Your application will reflect your own approved data and plan.

    The following example shows an application built around a development orders dataset. Your screens, reports and questions will reflect your own approved tables and application plan.

    Look up a record and inspect the returned values and report details:

    ![Example application showing an order lookup and its result](../build-app/images/run-app-1.png)

    ![Expanded report details showing the report scope, returned row count and execution time](../build-app/images/run-app-2.png)

    Switch to the summary view to explore report results:

    ![Example operations summary with status counts and a bar chart](../build-app/images/review-report.png)

    Ask a natural-language question and review the answer alongside its supporting report evidence:

    ![Natural-language chat showing an order-status question, answer and tool-activity panel](../build-app/images/order-status.png)

    Your application contains a report browser, question input, evidence-based answers, and a visible tool activity panel. The model selects a report ID from a reviewed catalog. Application code runs its fixed SQL through python-oracledb and returns bounded results. The model does not receive an arbitrary SQL execution tool.

    > **Note** Due to the non-deterministic nature of application generation with generative AI, your final application might look different. This workshop is meant to show how to create your own application vs sharing a pre-built application.

## Task 2: Review the solution architecture

1. Review the diagram and the development and runtime connections described below.

    ![Notional architecture showing Codex and local SQLcl MCP for development, and a local Python app connecting independently to Autonomous AI Database and OCI Generative AI at runtime](images/solution-architecture.svg)

    The development connection is `Codex → local SQLcl MCP → Autonomous AI Database`. The runtime connection is `Python → python-oracledb → database`, with selected report results passed to OCI Generative AI through the OCI Python SDK for the answer. Codex remains the development assistant; its account and data handling are separate from OCI runtime authentication. Neither local stdio MCP nor a local app URL needs to be published to the internet.

## Task 3: Choose your workshop route

1. Choose the route that matches your available database access using the following table.

    | Route | Best fit | Tradeoff |
    | --- | --- | --- |
    | SQLcl MCP, recommended for the full lab | Repeated live metadata inspection and report validation from Codex | Requires SQLcl/Java, a saved connection and a client network route |
    | Approved metadata export | Initial discovery/planning when agent database access is unavailable | No live verification; the data owner must run SQL checks separately |

    For the full live workflow, SQLcl MCP is the workshop recommendation because it provides an existing Oracle connector for both inspection and SQL checks. If you already use SQL Developer for VS Code, its connection manager can prepare the saved connection; Codex still needs its own MCP configuration. Choose the export route when avoiding connection setup is more valuable than immediate live validation.

    This workshop connects an existing SQLcl MCP server. It does not require a custom MCP implementation or a hosted server. Start with approved aggregates and read access. You may use authorized database administrator credentials locally to create the restricted lab user. Codex and the application use only the restricted account.

    The workshop distributes prompts and inline planning outlines, not a completed application. You generate and review code locally in stages: connection check, two reports, interface, then agent and tests. Completion requires verifying two reports against trusted SQL results. If live MCP access is unavailable, use the metadata-export discovery route in Lab 4 and arrange SQL verification with the data owner.

    You may now **proceed to the next lab**.

## Learn More

* [OpenAI desktop documentation](https://learn.chatgpt.com/docs/app)
* [SQLcl MCP overview](https://docs.oracle.com/en/database/oracle/sql-developer-vscode/26.3/sqdnx/sqlcl-mcp-server.html)
* [Oracle Python connection documentation](https://python-oracledb.readthedocs.io/en/stable/user_guide/connection_handling.html)

## Acknowledgements

**Authors**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience

**Last Updated By/Date:**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience December 2026
