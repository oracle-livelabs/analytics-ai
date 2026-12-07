# Deploy Agents and Register Them in AI Registry

## Introduction

So far, you’ve developed both agents and tested them in the Playground. In this lab, you will configure the agent cards, which are used to adverdise the capabilities of an agent so that human users or other agents understand how to use them. Then you will deploy the agents and register them in the AI Registry so that they can be called through the Agent Hub in the next lab

The AI Registry is a repository for controlling access to agents. Those deployed in AIDP, as well as external agents deployed elsewhere can be registed in the AI Registry as long as they cohere to A2A protocol and advertise an agent card. Permissons for agents are defined in the AI Registry, then users call them from the Agent Hub.

Estimated Time: 10 minutes

### Objectives

- Create agent cards that describe the capabilites of each agent.
- Deploy the two agents and review their details.
- Register each agent to the AI Registry.

### Prerequisites

- Completion of the previous labs.

## Task 1: Prepare Agent Card and Deploy the Expense Agent

1. From the homepage, select **Agents** then `expense_agent`. In the upper-right toolbar, select the icon to **Edit agent metadata**, the card icon beside **Actions**.

ADD IMAGE

2. Add the following **Name**,  **Description**, and **Version** to the agent card.

    | Name | Description | Version |
    | --- | --- | --- |
    | Expense Review Agent | Reviews ACME expense claims against policy and summarizes claimed spending by period. | 1.0 |

ADD IMAGE

3. Under **Agent skills**, select **Add a skill** twice. Fill in the following information for the two agent skills. Optionally add examples of queries that exhibit the two skills, as these are helpful for understanding how to use them. Select **Save**.

    | Skill name | Skill ID | Description | Tags |
    | --- | --- | --- | --- |
    | `Review expense claims` | `review_expenses` | `Review weekly sales and renewals` | `expenses, policy` |
    | TODO add analytics skill name | todo add analytics skill id | todo add analytics skill description | todo add analytics skill tag |

ADD IMAGE

4. Select **Deploy**. For **Active AI Compute** select **workshop_compute**. Leave the other settings untouched and select **Deploy**.

ADD IMAGE

5. After a few moments the deployment will complete. Select the **Details** tab to view the URLs you can use to call the agent. The agent card endpoint is used to discover the agent capabilities you added to the agent card, while the chat endpoint is used to talk to the agent and the A2A endpoint is used for other agents to talk to it.

ADD IMAGE

6. Interactions that user's have with the deployed agent can be viewed on the **Sessions** tab, while metrics related to performance and token usage can be viewed on the **Metrics** tab.

ADD IMAGE

## Task 2: Prepare Agent Card and Deploy the Weekly Business Review Agent

1. Open the `WeeklyBusinessReview` agent. In the upper-right toolbar, select the icon to **Edit agent metadata**, the card icon beside **Actions**.

2. Add the following **Name**,  **Description**, and **Version** to the agent card.

    | Name | Description | Version |
    | --- | --- | --- |
    | Expense Review Agent | Reviews ACME expense claims against policy and summarizes claimed spending by period. | 1.0 |

ADD IMAGE

3. Under **Agent skills**, select **Add a skill** once. Fill in the following information for the agent skill. Optionally add examples of queries that exhibit the skill, as that is helpful for understanding how to use it. Select **Save**

    | Skill name | Skill ID | Description | Tags |
    | --- | --- | --- | --- |
    | `Review weekly sales and renewals` | `weekly_business_review` | `Summarize a regional Enterprise pipeline and identify the accounts behind renewal exposure.` | `pipeline, renewals` |

4. Select **Deploy**. For **Active AI Compute** select **workshop_compute**. Leave the other settings untouched and select **Deploy**. Wait for the deployment to complete, then optionally review the details of the deployed agent.

ADD IMAGE

## Task 3: Register Both Deployed Agents

1. Select **AI Registry** from the sidebar. This opens the **Agents** tab of the registry. You will only be registering agents, but MCP servers and credentails used for external agent access can also be registered.

ADD IMAGE

2. Select **Register** in the top right corner, then **Agent**. 

ADD IMAGE

3. In the popup window, keep **Local Agent** selected. Make sure **workshop_workspace** is selected and select the `expense_agent`. Select **Next**.

ADD IMAGE

4. You will see a preview of the agent card. Confirm that everything looks right and select **Register**. The agent will appear in the registry.

ADD IMAGE

5. Repeat the same steps for the `WeeklyBusinessReview` agent. Select **Register** and **Agent**, then choose `WeeklyBusinessReview` and **Next**. Review the agent card and select **Register**.

    ![Weekly Business Review local agent ready to register, with card version, description, and skill](images/register-weekly-agent.jpg)

6. When finished you should see both agents in the AI Registry. If you intended for other users to use the agent, you could select the three dots on the agent, choose **Edit Permissions**, then provide the required permissions.

ADD IMAGE


Your agents are now ready to be called from the Agent Hub.

## Learn More

- [Deploy an agent and configure its agent card](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)
- [Register a local agent in AI Registry](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-registry.html)
- [AI Registry and agent permissions](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/permissions-model.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
