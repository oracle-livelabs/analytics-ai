# Use Both Agents in Agent Hub

## Introduction

In this lab, you’ll use the two agents you registered as someone on the expense or sales team would. First you’ll review Maya Chen’s hotel claim and see what the reviewer still needs from her. Then you’ll open the weekly sales dashboard and change the reporting week to find out why the amount at risk dropped in APAC.

Estimated Time: 25–35 minutes

### Objectives

- Start a chat from a registered agent’s card.
- Find the expense claim and policy passage behind a review, then explore spending by month.
- Change a dashboard filter and use the account details to explain a change in renewal risk.

### Prerequisites

Complete Lab 3 and have both registered card names handy. Sign in with the reservation account that can use those cards. The agents run on AI compute and use your Spark cluster to read the tables.

## Task 1: Find Your Expense Review Agent

1. Return to the home page of your reservation's AIDP instance. On the **Experience Agent Hub** tile, select **Open Agent Hub**. If prompted to sign in, use your Workbench reservation account. Keep the Workbench tab available so you can compare the registered card names.

2. In Agent Hub, select **Registry**, then **Agents**. Look for your expense card by the name and description you entered in Lab 3. The example is **Expense Review Agent**.

    ![Agent Hub Registry listing the Expense Review Agent and Weekly Business Review](images/hub-registered-agents.jpg)

3. Select the expense card. When the chat opens, look for its name beside the **@** symbol in the prompt field. Questions in this chat go to the expense agent. You’ll open a separate chat for the weekly review.

## Task 2: Check a Claim and Its Policy Evidence

1. Paste the question below into the expense chat and select **Send**. The date picks out Maya’s hotel stay. `INITIAL` asks the agent to use the evidence available at first review.

    ```text
    <copy>
    Review Maya Chen's expenses dated October 6, 2026 using INITIAL evidence. Show an interactive review dashboard.
    </copy>
    ```

2. Give the agent a few minutes to look up the claim and policy. When the dashboard appears, look for Maya Chen (`E2000`), one lodging claim (`X2026-00287`), and **USD 245.00** claimed. The policy source should show **ACME-EXP-2.0**, effective January 1, 2026, and `acme-expense-policy.pdf`.

    If Hub shows **Chat runtime error**, give the request time to finish. Select **Registry**, then reopen the original conversation under **Chats** by the first words of your question. A completed dashboard may be waiting in the saved chat.

    ![Expense Review in Agent Hub showing Maya Chen, the INITIAL evidence scope, USD 245, and the policy PDF](images/maya-claim-review.jpg)

3. Scroll to the rule details and find **LODGE-01**. Maya booked through the travel portal and has an itemized receipt. What’s still missing? The `INITIAL` record shows `UNKNOWN` for the upgrade preapproval and an empty approval reference. **Needs information** tells the reviewer to ask for the record showing the upgrade was approved before the cost was incurred.

4. Stay in the same chat. This time, ask for monthly spending across all employees.

    ```text
    <copy>
    Show a dashboard of monthly claimed spending for all employees from May 1 through October 31, 2026 using INITIAL evidence.
    </copy>
    ```

5. Look at the dates and snapshot above the chart. For May 1 through October 31 using `INITIAL`, you should see **5,000 claims**, **USD 568,394.55** claimed, and **6 of 6 groups displayed**. Scroll to the table and find `2026-09`. September accounts for **982 claims** and **USD 111,062.07** of that total.

    ![Monthly claimed spending dashboard showing six months of INITIAL claims and total spend of USD 568,394.55](images/monthly-expense-dashboard.jpg)

6. If you’d like to try an employee lookup, return to **Registry** and select the expense card to start a fresh chat. Ask `Before reviewing any October 2026 expenses, search the employee directory for Alex Morgan. List the matching employee IDs and ask me which one to review.` Two employees share that name, `E2008` and `E2009`. The agent should ask which one you have in mind.

## Task 3: Identify the Accounts Behind Renewal Exposure

1. Return to **Registry** and open **Agents**. Select your weekly review card. If you used the example name, choose **Weekly Business Review**. This opens a chat with the sales agent.

2. Start with North America so you can see what changes when you switch regions. Include the words `interactive dashboard` in this agent’s request.

    ```text
    <copy>
    Show an interactive dashboard for the North America Enterprise weekly business review for the week of July 27, 2026.
    </copy>
    ```

3. In the heading, find **North America Enterprise** and the week of July 27. The three cards show **USD 10,800,000** in pipeline including Closed Won, **21 opportunities**, and **USD 6,150,000** in at-risk annual recurring revenue (ARR). The chart breaks down pipeline by stage. The grid below it shows the accounts whose Medium or High renewal risk contributes to that ARR.

    ![Agent Hub interactive North America weekly review showing the three metrics, stage chart, and renewal accounts](images/weekly-na-pipeline.jpg)

4. Leave **Week starting** at **2026-07-27**, change **Region** to **APAC**, and select **Apply filters**. The heading should now show APAC. For the same week, you’ll see **USD 5,750,000** in pipeline across **13 opportunities** and **USD 4,050,000** in at-risk ARR.

5. On the APAC result, select **Review renewal risk**. The region and week carry over. Read the **Reason** column for **Account G** (USD 2,600,000) and **Account E** (USD 1,450,000). An integration issue delayed expansion for G, and engagement from E’s champion fell. Together the two accounts explain the full **USD 4,050,000**.

    ![APAC July renewal dashboard showing Account G and Account E, their reasons, and USD 4,050,000 at risk](images/weekly-apac-july-renewals.jpg)

6. On the newest dashboard, leave **Region** at **APAC**, change **Week starting** to **2026-08-03**, and select **Apply filters**. Which account dropped out of the grid? For August 3–9, only **Account G** appears, with **USD 2,600,000** at risk and **115 days** to renewal. In `renewal_accounts`, Account E’s August record shows Low risk. That takes its **USD 1,450,000** out of the at-risk total. You can compare both weeks with the APAC rows in setup, Task 6.

    ![APAC August renewal dashboard showing Account G as the sole medium-risk account with USD 2,600,000 at risk](images/weekly-apac-august-renewals.jpg)

## Task 4: Compare a Typed Follow-Up with a Dashboard Action

1. Return to July’s APAC renewal view by typing a question in the weekly review chat. This time you’ll supply the region and week yourself.

    ```text
    <copy>
    Show an interactive dashboard of renewal risk for APAC Enterprise for the week of July 27, 2026.
    </copy>
    ```

2. You should see the July dates and both accounts again. The dashboard buttons send the selected region and week for you. Include both when typing a follow-up so the agent can find the same records. With only “that same week,” it may fall back to the latest North America snapshot.

3. Now try a week outside the two reporting periods in the sales tables.

    ```text
    <copy>
    Show the APAC review for the week of October 5, 2026.
    </copy>
    ```

4. Look for the message that there’s no APAC snapshot for October 5 and the list of weeks you can choose. The tables cover the weeks starting July 27 and August 3 for North America, EMEA, and APAC. Without an October snapshot, the agent has no renewal balance to report for that week.

You’ve used one agent to identify the approval record a reviewer should ask Maya for and another to explain why APAC’s renewal exposure fell. If you’d like to explore further, choose EMEA in the weekly dashboard or ask the expense agent for a spending breakdown by department.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| An agent is missing in Hub. | Confirm the instance and signed-in account. Check the registered card name in Workbench. The facilitator can verify Hub access, registry **READ**, and **USE** on the individual agent. |
| A response comes from the wrong agent. | Return to **Registry**, choose the intended card, and start its chat before sending the prompt. |
| You see text or raw component data in place of the dashboard. | Open a chat from the intended card. For expenses, try the dashboard question in Task 2 and check the Lab 1 formatter in the Playground trace. For the weekly review, include `interactive dashboard` and check that the deployed project uses the Lab 2 Python file. After a project change, redeploy and try a fresh Hub chat. |
| Hub reports **Chat runtime error**. | Give the request time to finish, select **Registry**, then reopen the same conversation under **Chats**. If there’s still no result, resend the question once with its dates and filters. |
| The week or region differs from your selection. | On the newest dashboard, choose both values and select **Apply filters**. For a typed question, include the region and week in the message. |
| An agent reports a retrieval failure. | Check its deployment and compute. For a policy lookup, check that ingestion succeeded. For a weekly review, check the Spark cluster ID and confirm the sales tables are readable using the setup notebook. |

## Learn More

- [Open Agent Hub from AI Data Platform](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/open-agent-hub-from-ai-data-platform.html)
- [Select an agent for a chat](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/select-agent.html)
- [Understand the Agent Hub access model](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/agent-hub-access-model.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
