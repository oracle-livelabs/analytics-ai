# Use Both Agents in Agent Hub

## Introduction

In this lab, you’ll use Agent Hub to ask an expense question and a sales question. Agent Hub uses the registered agents’ descriptions and skills to select an agent for each request.

Agent Hub supports the A2UI protocol, which allows for the generation of rich output such as tables and charts. Both agents you created support generation of this output.

Estimated Time: 30 minutes

### Objectives

- Open Agent Hub from the AIDP homepage.
- Ask a question and check which agent handled it.
- Explore the Agent Hub and understand its capabilities.

### Prerequisites

- Completion of the previous labs.

## Task 1: Access the Agent Hub and Ask Questions

1. Return to the homepage of your AIDP instance. Find the tile that says **Experience Agent Hub** and select **Open Agent Hub**. If the sign-in page offers an active OCI session, select your workshop user. Otherwise, sign in with the same user you used for the AIDP workshop.

    ![AIDP home page with the Experience Agent Hub tile and Open Agent Hub button](images/open-agent-hub.jpg)

    If Oracle asks you to sign in again, choose your reservation’s tenancy and workshop username. Use the current password for that workshop user. If Oracle rejects it, return to the reservation’s **View Login Info** to check the username and tenancy. A Hub welcome screen can stay visible after the session expires. If **Send** returns you to Oracle sign-in, complete sign-in and check the chat history before repeating the question.

    If the loading indicator stays on screen after sign-in, refresh Agent Hub once. You can also return to the AIDP home page and select **Open Agent Hub** again. If the chat still does not open, stop here and contact the workshop administrator. Include the instance, region, and any error message you saw.

2. In the chat composer, select the badge icon to review the approval modes. **Ask for approval** asks before editing content or invoking an API. **Approve for me** still asks for actions the Hub identifies as potentially unsafe. The microphone icon provides audio input.

    ![Approval menu in the Agent Hub chat composer showing both approval modes](images/hub-chat-controls.jpg)

    To select an agent directly, open **Attach** (the plus sign) and choose **Choose an agent**. In **Agents Suggestions**, select a registered agent to add its name to the composer. **Upload files** is also available in the Attach menu.

    ![Registered Expense Review Agent and Weekly Business Review Agent in the Hub agent picker](images/choose-registered-agent.jpg)

3. To let Agent Hub choose an agent, start with an empty composer and no agent selected. Paste the question below and send it. If a request to invoke **Expense Review Agent** appears, approve it. To direct a request to that agent yourself, choose it from **Attach** and look for the **@Expense Review Agent** chip before sending.

    ```text
    <copy>
    Review Maya Chen's expenses dated October 6, 2026 using INITIAL evidence. Show an interactive review dashboard.
    </copy>
    ```

    ![Maya’s one-day INITIAL claim review request in the Agent Hub chat](images/maya-request.jpg)

4. While the request is running, select the chevron beside **Thinking...** to expand progress. Inspect any events that appear. If it stays empty, the panel gives you no routing or tool activity to verify.

    ![Expanded Thinking... progress on a running weekly request, with no tool events displayed](images/hub-response-progress.jpg)

    If the request stays on **Thinking...**, ends with **Chat runtime error**, or opens an empty conversation, reopen it once from **Chats**. If there is still no answer, start a new chat and select the agent explicitly from **Attach**. A **Completed in** timer can appear above an error. Check the actual reply and the events under **Thinking Activity**. [How Agent Hub processes requests](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/how-agent-hub-processes-requests.html)

    In the San Jose reservation, the Registry listed both agents. Expense and sales chats, including a plain-text sales question, returned the error shown below. If your direct retry also fails, record the prompt, time, region, and message for [workshop support](mailto:livelabs-help-analytics_us@oracle.com).

    To check the business answers in the same reservation, return to AIDP, select **Agents**, and open the project’s **Playground**. Choose **Create New Session**, wait for a session name, and send the question there. Use **expense\_agent** for steps 3–6 and 11, and **WeeklyBusinessReview** for steps 7–10. If Playground displays A2UI text, check the values in the grid data or ask for the same figures in plain text.

    ![San Jose Agent Hub returning Chat runtime error on the expense review and its monthly spending follow-up](images/expense-chat-runtime-error.jpg)

    When a reply arrives, check it against the source data. Maya Chen (**E2000**) has one INITIAL claim on October 6, **X2026-00287**, for USD 245.00. The receipt is attached and itemized. The upgrade preapproval is **UNKNOWN**, so the review should ask for the approval record.

    The completed Hub dashboards in this task were captured in a December 3 reservation. Compare the claim IDs, dates, and totals beside each example with the reply in your own chat.

    ![Example of Maya’s completed Hub review showing one USD 245 lodging claim and the request for upgrade preapproval](images/maya-claim-review.jpg)

5. Stay in the same chat. This time, ask for monthly spending across all employees.

    ```text
    <copy>
    Show a dashboard of monthly claimed spending for all employees from May 1 through October 31, 2026 using INITIAL evidence.
    </copy>
    ```

    ![Monthly spending prompt submitted in the same Agent Hub conversation](images/monthly-followup.jpg)

6. The monthly chart should cover May through October. Across all six months, the INITIAL snapshot contains 5,000 claims totaling USD 568,394.55. Check the September row for 982 claims and USD 111,062.07.

    ![Example of the completed monthly spending dashboard covering six months and 5,000 claims](images/monthly-expense-dashboard.jpg)

7. Select **New chat** in the left sidebar. In the fresh chat, send the question below without selecting an agent first. Check whether Agent Hub routes the request to **Weekly Business Review Agent**.

    ```text
    <copy>
    Show an interactive dashboard for the North America Enterprise weekly business review for the week of July 27, 2026.
    </copy>
    ```

    ![North America Enterprise review prompt in a new Agent Hub chat](images/weekly-new-chat.jpg)

8. Check the dashboard’s region and reporting week. For North America, July 27–August 2, the pipeline including Closed Won is USD 10,800,000 across 21 opportunities. Medium and High renewal ARR is USD 6,150,000.

    ![Example of the completed North America dashboard with USD 10.8 million in pipeline and USD 6.15 million in at-risk renewals](images/weekly-na-pipeline.jpg)

    If you are using Playground, ask **In plain text, show the North America Enterprise weekly business review for July 27 to August 2, 2026. Include pipeline, opportunities and at-risk renewals.** Check the three accounts behind the total. Account A contributes USD 2.40 million, H contributes USD 1.95 million, and B contributes USD 1.80 million.

    ![North America July sales and renewal figures returned in the San Jose Playground](images/weekly-july-playground.jpg)

9. Compare renewal risk across two weeks. Start a new chat, choose **Weekly Business Review Agent** from **Attach**, and send the July request.

    ```text
    <copy>
    Show an interactive dashboard for APAC renewal risk for the week of July 27, 2026.
    </copy>
    ```

    Look for **Account G** at **USD 2,600,000** and **Account E** at **USD 1,450,000**. Together they account for **USD 4,050,000** in at-risk renewals.

    ![Example of the July APAC renewal dashboard with Accounts G and E](images/weekly-apac-july-renewals.jpg)

10. In the same chat, request the next reporting week.

    ```text
    <copy>
    Show an interactive dashboard for APAC renewal risk for the week of August 3, 2026.
    </copy>
    ```

    Look for **Account G** at **USD 2,600,000**. Account E has left the at-risk group, explaining the **USD 1,450,000** decline.

    ![Example of the August APAC renewal dashboard with Account G remaining at risk](images/weekly-apac-august-renewals.jpg)

11. For an optional employee-directory test, start a new chat with **Expense Review Agent**. Ask **Review the October 2026 expenses for Alex Morgan using INITIAL evidence.** Two employees match. The agent should offer **E2008** and **E2009** and ask which one to review.


## Task 2: Explore Agent Hub

1. Select **Registry** in the Agent Hub sidebar. On **Agents**, look for **Expense Review Agent** and **Weekly Business Review Agent**.

    ![Agent Hub Registry listing Expense Review Agent and Weekly Business Review Agent in the San Jose reservation](images/reservation-registered-agents.jpg)

    You can start a conversation here as well. Open the three-dot menu on an agent’s row and select **Chat**. The composer opens with that agent selected.

2. Open **Topics** to inspect the topic list. Topics group agents for an audience, such as managers who use several agents for an executive review. An empty list shows **No items to display**. If your role permits it, **Add Topic** is available here. You can complete the exercise without creating a topic.

    ![Topics tab showing zero topics and the Add Topic button](images/hub-registry-topics.jpg)

3. Select your username in the bottom corner. A learner may see only **Profile** and **Log out**, as in the San Jose reservation. In that case, continue to step 5. If you have Agent Hub administrator access, select **Administration** and inspect the settings in step 4.

    ![Profile menu with the Administration option](images/hub-administration-menu.jpg)

4. Under **Orchestrator setup**, find **Runtime settings** and inspect the **Region** and **Model** fields. Under **Guardrails**, locate the controls for personally identifiable information, content moderation, and prompt injection detection. **Topic permissions** has a **Set permission** control. If a banner says the current execution configuration could not be loaded, the displayed values cannot confirm the active settings. This is a read-only exercise. Leave the settings as you found them.

    ![Orchestrator setup with runtime, guardrail, and topic permissions controls and a configuration loading warning](images/hub-administration-settings.jpg)

5. To continue exploring, open **New chat**, choose **Weekly Business Review Agent** from **Attach**, and check that its name appears in the composer. You can now pose a question directly to that agent, such as the APAC renewal question in Task 1.

    ![A new Agent Hub conversation with Weekly Business Review Agent selected in the composer](images/hub-selected-weekly-agent.jpg)

## Learn More

- [Open Agent Hub from AI Data Platform](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/open-agent-hub-from-ai-data-platform.html)
- [Select an agent for a chat](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/select-agent.html)
- [Understand the Agent Hub access model](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/agent-hub-access-model.html)
- [Understand the Hub processing region and model](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/understand-agent-hub-model-configuration.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
