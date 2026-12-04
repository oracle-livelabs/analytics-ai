# Deploy Both Agents and Register Them in AI Registry

## Introduction

So far, you’ve used both agents in the Playground. In this lab, you’ll give each one a name and description that someone in Agent Hub will recognize. Then you’ll deploy the agents to your AI compute and register their cards in AI Registry. In Lab 4, you’ll use those same cards to start a chat.

Estimated Time: 25–35 minutes

### Objectives

- Describe what each agent can do on its agent card.
- Deploy the two projects and find their endpoint URLs.
- Register each agent and match its card to the project you deployed.

### Prerequisites

Complete the Playground exercises in Labs 1 and 2 and use the same workspace and reservation account. To deploy, your account needs at least **MANAGE** on each workspace agent and **USE** on the AI compute. To register the agents, it also needs at least **USE** for agents in AI Registry.

## Task 1: Prepare the Two Agent Cards

1. In your workspace, open `expense_agent`. In the upper-right toolbar, select **Edit agent metadata**, the card icon beside **Actions**. In **Edit agent card**, leave **Table** selected so you can edit **Basic details**.

2. Give the expense card the name and description in the first row, or use wording that describes what your agent does. Include your reservation’s naming suffix if you were assigned one. Keep the version already on the card, or enter `1.0.0` if the field is empty. Note the name and version so you can recognize the card later.

    | Workspace project | Suggested card name | Description |
    | --- | --- | --- |
    | `expense_agent` | Expense Review Agent | Reviews ACME expense claims against policy and summarizes claimed spending by period. |
    | `WeeklyBusinessReview` | Weekly Business Review | Shows weekly Enterprise sales pipeline by stage and identifies accounts with Medium or High renewal risk for a selected region and week. |

3. Under **Agent skills**, expand the existing skill or select **Add a skill**. Fill in the expense column below and select **Save**. A skill on the card describes something the agent already does.

    | Card field | Expense agent | Weekly review agent |
    | --- | --- | --- |
    | Skill name | `Review expense claims` | `Review weekly sales and renewals` |
    | Skill ID | `review_expenses` | `weekly_business_review` |
    | Description | `Check a claim against ACME policy using its expense date and evidence snapshot.` | `Summarize a regional Enterprise pipeline and identify the accounts behind renewal exposure.` |
    | Tags | `expenses, policy` | `pipeline, renewals` |

4. Open `WeeklyBusinessReview` and select the same card icon. Use the weekly review row from step 2 for the card and the weekly review column from step 3 for the skill. Select **Save** and note this card’s name and version too.

    ![Edit agent card with the weekly review skill name, ID, description, and tags filled in](images/weekly-agent-card.jpg)

## Task 2: Deploy the Two Agent Projects

1. Open `expense_agent` in your workspace. Select **Deploy** in the upper right. In **Deploy Agent**, open **Active AI compute** and select the assigned compute, usually `workshop_ai_compute`.

2. Under **Authorize using**, leave **AIDP** selected. Both projects use this setting in the reservation. The screenshot shows the dialog for the weekly review project.

    ![Deploy Agent dialog for the weekly review project with workshop AI compute and AIDP selected](images/deploy-weekly-agent.jpg)

3. Select **Deploy** and open **Details**. When the toolbar changes to **Redeploy**, look under **Basic details** for **Status** of **DEPLOYED**. If the page still shows the earlier status, reload it and reopen **Details**. Under **Deployment configuration**, you should see your **Deployed AI Compute** and **Yourself** for **Run as** in this reservation.

4. Copy the **Id** from **Basic details** into your notes. You’ll see it again after `/agentendpoint/` in the **Chat endpoint URL**, **A2A endpoint URL**, and **Agent card URL**. The card URL gives you a way to recognize your deployment if someone else uses a similar card name.

    ![Deployed expense project showing its active AI compute, Run as identity, and three endpoint URLs](images/deployed-expense-agent.jpg)

5. Repeat steps 1–4 for `WeeklyBusinessReview`, using the same AI compute. Record its agent ID alongside its card name. Each project gets its own endpoint.

    If you change either project after deployment, save your edits and select **Redeploy**. This publishes your changes at the same endpoint.

## Task 3: Register Both Deployed Agents

1. Select **AI Registry** in the Workbench navigation and open **Agents**. If you see a card with the name you chose, open it. Compare the agent ID in the card URL with the ID in your notes. A match means your project is already registered. Continue with whichever project still needs a card.

2. Select **Register**, then **Agent**. The **Register agent** dialog opens with **Local agent** selected. Both agents were built and deployed in this AIDP instance.

3. Choose your workspace and the `expense_agent` project, then select **Next**. In **Details view**, look for the card name and version from Task 1 and your expense agent ID in the URL. Select **Register**.

4. Repeat for the weekly review. You’ll select `WeeklyBusinessReview` in the **Agent** list, then see its card name on the next screen. If you used the examples, that’s **Weekly Business Review**, with the skill **Review weekly sales and renewals**. Select **Register**.

    ![Weekly Business Review local agent ready to register, with card version, description, and skill](images/register-weekly-agent.jpg)

    If a project is missing from the **Agent** list, open its **Details** tab and confirm **DEPLOYED** and a populated **Agent card URL**. Then recheck the workspace selection. If the registration action is unavailable, ask the facilitator to verify your registry permissions.

## Task 4: Verify the Registry Entries

1. On the **Agents** tab in **AI Registry**, use **Filter agents** to find the expense card. Open it and look at the description, creator, source, and version. If the card hasn’t appeared yet, reload the page.

2. Match the ID in the card URL to the expense deployment ID you saved. Do the same for the weekly review. You now have the names of the two cards you’ll select in Agent Hub.

    ![Workbench AI Registry with the Expense Review Agent and Weekly Business Review cards](images/both-registered-agents.jpg)

3. Use your reservation account for **Lab 4**. It needs access to Agent Hub, at least **READ** for agents in AI Registry, and **USE** on each individual card. If either card is missing in Hub, your facilitator can check **Actions**, then **Edit permissions** on that card for your user or role.

Continue to **Lab 4** to try each agent in its own chat.

## Learn More

- [Deploy an agent and configure its agent card](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html)
- [Register a local agent in AI Registry](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ai-registry.html)
- [AI Registry and agent permissions](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/permissions-model.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
