# Deploy Agents and Register Them in AI Registry

## Introduction

So far, you’ve developed both agents and tested them in the Playground. In this lab, you’ll describe their capabilities on agent cards, deploy the agents, and register them for use in Agent Hub.

AI Registry controls access to registered agents. It can register agents deployed in AIDP and external agents that support the A2A protocol and publish an agent card.

Estimated Time: 25–35 minutes

### Objectives

- Create agent cards that describe the capabilities of each agent.
- Deploy the two agents and review their details.
- Register each agent to the AI Registry.

### Prerequisites

- Completion of the previous labs.

## Task 1: Prepare Agent Card and Deploy the Expense Agent

1. From the homepage, select **Agents** then **expense\_agent**. In the upper-right toolbar, select the card icon immediately to the left of **Deploy**. The **Edit agent card** dialog opens.

    ![Agent metadata icon in the expense project toolbar](images/expense-metadata-button.jpg)

2. Add the following **Name**,  **Description**, and **Version** to the agent card.

    | Name | Description | Version |
    | --- | --- | --- |
    | Expense Review Agent | Reviews ACME expense claims against policy and summarizes claimed spending by period. | 1.0 |

    ![Expense agent card with the name, description, and version fields](images/expense-card-fields.jpg)

3. Under **Agent skills**, select **Add a skill** twice. Enter one row from the table for each skill. Expand each skill and check that its name, ID, and description match the same row. Optionally add an example question for each skill, then select **Save**.

    | Skill name | Skill ID | Description | Tags |
    | --- | --- | --- | --- |
    | **Review expense claims** | **review\_expenses** | **Check employee claims against the ACME expense policy and draft a follow-up email.** | **expenses, policy** |
    | **Summarize expense spending** | **summarize\_expenses** | **Summarize claimed spending by month, category, department, region, or employee.** | **expenses, analytics** |

    ![Agent card with expense claim review and spending summary skills](images/expense-card-skills.jpg)

4. Select **Deploy**. For **Active AI Compute**, choose **workshop\_ai\_compute** from your workspace. Keep the other defaults and select **Deploy**.

    ![Expense agent deployment with the active workshop AI compute](images/deploy-expense-agent.jpg)

5. When deployment completes, open **Details** and check for **DEPLOYED**. If deployment fails, return to **Flow** and reopen the five tools. In **expense\_dashboard**, confirm that the formatter ZIP and **1/1 enabled** appear on **Package**. Reattach the ZIP if that tab is empty, reopen the project to verify it persisted, and deploy again. The agent card URL identifies the agent and lists its skills. The chat and A2A endpoints let clients send requests to the deployed agent.

    ![Deployed expense agent Details with its agent card, chat, and A2A endpoints; environment-specific URL portions obscured](images/expense-deployment-details.jpg)

    When updating an already deployed agent, open **Notifications** (the bell) after **Redeploy** finishes. Find the newest **Deploy agent** entry for your project and check for **Success**. **Details** can continue to show an earlier **DEPLOYED** status after an update fails. The San Jose reservation produced the successful notification below when it deployed the revised expense agent.

    ![Production redeployment notification for expense_agent showing Success](images/expense-redeployment-success.jpg)

6. Open **Sessions** to view interactions and check each session’s endpoint origin. On **Metrics**, the **Deployment** filter defaults to **TEST**. Select **DEPLOYMENT** to view production performance and token usage.

    ![Expense agent Sessions tab showing the endpoint origin of recorded interactions](images/expense-sessions.jpg)

## Task 2: Prepare Agent Card and Deploy the Weekly Business Review Agent

1. Open the **WeeklyBusinessReview** agent. In the upper-right toolbar, select the card icon immediately to the left of **Deploy**. The **Edit agent card** dialog opens.

2. Add the following **Name**,  **Description**, and **Version** to the agent card.

    | Name | Description | Version |
    | --- | --- | --- |
    | Weekly Business Review Agent | Reviews weekly Enterprise sales pipeline and identifies accounts with renewal risk for a selected region and reporting week. | 1.0 |

    ![Weekly Business Review agent card with name, version, and description](images/weekly-card-fields.jpg)

3. Under **Agent skills**, select **Add a skill**. Enter the values below, optionally add an example question, and select **Save**.

    | Skill name | Skill ID | Description | Tags |
    | --- | --- | --- | --- |
    | **Review weekly sales and renewals** | **weekly\_business\_review** | **Summarize a regional Enterprise pipeline and identify the accounts behind renewal exposure.** | **pipeline, renewals** |

4. Select **Deploy**. For **Active AI Compute**, choose **workshop\_ai\_compute**. Keep the other defaults, select **Deploy**, and wait for deployment to complete.

    ![Weekly Business Review deployment with the active workshop AI compute](images/deploy-weekly-agent.jpg)

## Task 3: Register Both Deployed Agents

1. Select **AI Registry** from the sidebar. Use the **Agents** tab for this task. AI Registry also supports MCP servers and credentials for external agents.

    ![The Agents tab in AI Registry](images/registry-agents.jpg)

2. Select **Register** in the top right corner, then **Agent**. 

    ![Register menu with the Agent registration option](images/register-menu.jpg)

3. Keep **Local Agent** selected. Check that the preselected workspace is the one where you built both agents (**Lab\_workspace** in the workshop environment). Select **expense\_agent**, wait for **Next** to become available, and select it.

    ![Local agent registration with the expense project selected](images/register-expense-project.jpg)

4. In the agent card preview, check for **Expense Review Agent** and the two expense skills. Select **Register**.

    ![Registration preview of Expense Review Agent and its skills](images/register-expense-preview.jpg)

5. Select **Register**, then **Agent**. In the same workspace, choose **WeeklyBusinessReview** and select **Next**. Check the preview for **Weekly Business Review Agent** and its weekly sales and renewals skill, then select **Register**.

    ![Weekly Business Review local agent ready to register, with card version, description, and skill](images/register-weekly-agent.jpg)

6. Check that **Expense Review Agent** and **Weekly Business Review Agent** both appear in AI Registry. To inspect access, open the agent’s three-dot menu and select **Edit permissions**. This dialog is where you can grant access to other users. For this exercise, select **Cancel** after inspecting it.

    ![Expense Review Agent and Weekly Business Review Agent in the registry](images/registered-expense-and-sales.jpg)


Use the two registered display names when you select agents in Lab 5.

## Learn More

- [Deploy an agent and configure its agent card](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)
- [Register a local agent in AI Registry](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-registry.html)
- [AI Registry and agent permissions](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/permissions-model.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
