# Workshop Details

## Title

Create, Deploy, and Use Agents in Oracle AI Data Platform

## Short Description

Build two agents in Oracle AI Data Platform and try them in Agent Hub. Use one to review an expense against policy and the other to find the accounts behind a change in renewal risk.

## Long Description

In a LiveLabs reservation, you’ll create the `agent_data_assets` catalog. You’ll load claims and employees and index the ACME expense policy in `acme_expenses`, then load pipeline and renewals in `sales_review`. In Visual Builder, you’ll connect five tools so the Expense Review Agent can look up claims, find policy passages, draft an email, and prepare the response. In the Code Editor, you’ll configure a Python agent that reads pipeline and renewal records for a region and week. Try both in the Playground, deploy them, and register their cards. In Agent Hub, check a hotel claim and change the week on the sales dashboard to see which renewals need attention.

## Workshop Outline

| Entry | Learner outcome | Estimated time |
| --- | --- | --- |
| [Introduction](introduction/introduction.md) | Get to know Workbench, Master Catalog, the Playground, AI Registry, and Agent Hub. | 5–10 minutes |
| [Environment and Data Setup](environment-setup/environment-setup.md) | Create one catalog with two schemas, upload four tables, and index the expense policy. | 30–45 minutes |
| [Lab 1 · Visual Builder](visual-agent/visual-agent.md) | Connect five tools and check Jordan Rivera’s review against the claims and policy. | 55–75 minutes |
| [Lab 2 · Code Editor](code-agent/code-agent.md) | Configure the weekly review agent and find the accounts behind the APAC renewal total. | 30–40 minutes |
| [Lab 3 · Deployment and AI Registry](ai-registry/ai-registry.md) | Deploy both agents and register each agent’s card. | 25–35 minutes |
| [Lab 4 · Agent Hub](agent-hub/agent-hub.md) | Review a lodging claim, explore monthly spending, and compare two weeks of renewal risk. | 25–35 minutes |

## Audience, Prerequisites, and Duration

The workshop is for learners new to building agents in AIDP. You’ll need an active reservation, a browser, and a plain-text editor to change two settings in the Python file. The reservation provides the workspace, Spark and AI compute, and access to the catalog, models, and agent features used in the exercises. The workshop includes the data, policy, code, and formatter.

Allow **2 hours 50 minutes to 4 hours** for the six entries. The optional setup notebook adds 5–10 minutes. Compute startup, policy ingestion, and deployment can add time.

## Delivery

The sandbox manifest contains six entries. The introduction and setup are unnumbered, followed by four numbered labs. The [preview guide](README.md) explains how to open the learner entry page.
