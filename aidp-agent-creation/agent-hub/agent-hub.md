# Use Both Agents in Agent Hub

## Introduction

In this lab, you will use Agent Hub to interact with the two agents that you created, deployed, and registered in the AI Registry. Agent Hub uses intelligent routing to automatically route queries to the appropriate agent based on the question and the agent cards.

Agent Hub supports the A2UI protocol, which allows for the generation of rich output such as tables and charts. Both agents you created support generation of this output.

Estimated Time: 30 minutes

### Objectives

- Open Agent Hub from the AIDP homepage.
- Ask a question and check which agent handled it.
- Explore the Agent Hub and understand its capabilities.

### Prerequisites

- Completion of the previous labs.

## Task 1: Access the Agent Hub and Ask Questions

1. Return to the homepage of your AIDP instance. Find the tile that says **Experience Agent Hub** and select **Open Agent Hub**. You may be prompted to sign in, use the same credentials you use to sign in to OCI.

    ![AIDP home page with the Experience Agent Hub tile and Open Agent Hub button](images/open-agent-hub.jpg)

2. The Agent Hub chat interface will open. Select the badge icon to review the approval modes. **Ask for approval** means Agent Hub will ask your approval before invoking a specific agent. **Approve for me** allows Agent Hub to invoke registered agents without your specific pre-approval. The microphone icon lets you provide audio input.

    ![Approval menu in the Agent Hub chat composer showing both approval modes](images/hub-chat-controls.jpg)

    To select an agent directly, select the plus icon and choose **Choose an agent**. Select a registered agent to add its name. **Upload files** is also available in the Attach menu.

    ![Registered Expense Review Agent and Weekly Business Review Agent in the Hub agent picker](images/choose-registered-agent.jpg)

3. To let Agent Hub choose an agent, start with no agent selected. Paste the question below and send it. If a request to invoke **Expense Review Agent** appears, approve it.

    ```text
    <copy>
    Review Maya Chen's expenses dated October 6, 2026 using INITIAL evidence. Show an interactive review dashboard.
    </copy>
    ```

    ![Maya’s one-day INITIAL claim review request in the Agent Hub chat](images/maya-request.jpg)

4. While the request is running, select the chevron beside **Thinking...** to view the thinking events in progress. You can inspect any events that appear.

    ![Expanded Thinking... progress on a running weekly request, with no tool events displayed](images/hub-response-progress.jpg)

    Agent Hub will respond with relevant information about Maya's expenses, as well as a relevant visualization.

    ![Example of Maya’s completed Hub review showing one USD 245 lodging claim and the request for upgrade preapproval](images/maya-claim-review.jpg)

5. Stay in the same chat. This time, ask for monthly spending across all employees.

    ```text
    <copy>
    Show a dashboard of monthly claimed spending for all employees from May 1 through October 31, 2026 using INITIAL evidence.
    </copy>
    ```

    ![Monthly spending prompt submitted in the same Agent Hub conversation](images/monthly-followup.jpg)

6. The monthly chart should cover May through October. Across all six months, the INITIAL snapshot contains 5,000 claims totaling USD 568,394.55.

    ![Example of the completed monthly spending dashboard covering six months and 5,000 claims](images/monthly-expense-dashboard.jpg)

7. Select **New chat** in the left sidebar. In the fresh chat, send the question below without selecting an agent first. Check whether Agent Hub routes the request to **Weekly Business Review Agent**.

    ```text
    <copy>
    Show an interactive dashboard for the North America Enterprise weekly business review for the week of July 27, 2026.
    </copy>
    ```

    ![North America Enterprise review prompt in a new Agent Hub chat](images/weekly-new-chat.jpg)

8. Check the dashboard’s region and reporting week. For North America, July 27–August 2, the pipeline including Closed Won is USD 10,800,000 across 21 opportunities.
    ![Example of the completed North America dashboard with USD 10.8 million in pipeline and USD 6.15 million in at-risk renewals](images/weekly-na-pipeline.jpg)


9. Compare renewal risk across two weeks. Start a new chat, choose **Weekly Business Review Agent** from **Attach**, and send the below request.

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

Now to further explore the Agent Hub features.

1. Select **Registry** in the Agent Hub sidebar. On **Agents**, look for **Expense Review Agent** and **Weekly Business Review Agent**.

    ![Agent Hub Registry listing Expense Review Agent and Weekly Business Review Agent in the San Jose reservation](images/reservation-registered-agents.jpg)

    You can start a conversation here as well. Open the three-dot menu on an agent’s row and select **Chat**. The composer opens with that agent selected.

2. Open **Topics** to inspect the topic list. Topics group agents for an audience, such as managers who use several agents for an executive review. **Add Topic** is available here, you can optionally experiment with creating them.

    ![Topics tab showing zero topics and the Add Topic button](images/hub-registry-topics.jpg)

3. Select your **Administration** in the bottom corner. This is optional and only accessible if you are an Agent Hub admin.

    ![Profile menu with the Administration option](images/hub-administration-menu.jpg)

4. The **Orchestrator Setup** section allows you, as an Agent Hub Admin, to update the setting used for the orchestrator agent that delegates requests to your agents. Settings include the region and model used for the orchestrator, as well as the guardrails.

    Under **Topic Permissions** you can set who can create and manage topics.

    ![Orchestrator setup with runtime, guardrail, and topic permissions controls and a configuration loading warning](images/hub-administration-settings.jpg)


You have now finished this LiveLab covering agent creation in AIDP! Feel free to continue experimenting with creating, customizing, testing, deploying, and calling agents through Agent Hub.

## Learn More

- [Open Agent Hub from AI Data Platform](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/open-agent-hub-from-ai-data-platform.html)
- [Select an agent for a chat](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/select-agent.html)
- [Understand the Agent Hub access model](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/agent-hub-access-model.html)
- [Understand the Hub processing region and model](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/understand-agent-hub-model-configuration.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
