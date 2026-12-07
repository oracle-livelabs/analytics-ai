# Use Both Agents in Agent Hub

## Introduction

In this lab, you’ll use the two agents you registered as someone on the expense or sales team would. You will learn how the Agent Hub works as an interface for business users to call agents from. Agent Hub intelligently routres requests to the best agent for the job, meaning that business users do not need to understand the agents and their capabilities, they just need to ask their question and the proper agent will answer it.

Agent Hub supports the A2UI protocol, which allows for the generation of rich output such as tables and charts. Both agents you created support generation of this output.

Estimated Time: 30 minutes minutes

### Objectives

- Access Agent Hub from the AIDP Heompage.
- Ask questions and have agent hub intelligently route them to the correct agent.
- Explore the Agent Hub and understand its capabilities.

### Prerequisites

- Completion of the previous labs.

## Task 1: Access the Agent Hub and Ask Questions

1. Return to the homepage of your AIDP instance. Find the tile that says **Experience Agent Hub** and select **Open Agent Hub**. You may be prompted to sign in, if so use the same credentials you use to sign into OCI for your reservation.

ADD IMAGE

2. When the page loads, you will see the Agent Hub chat interface. The chat interface supports audio input. You can also select the plus icon to add a file to your query or explicity choose the agent you want to query. The badge icon allows you to toggle between **Ask for approval**, where Agent Hub will get your approval before sending your query ahead to the agent it has identified as being best for your question, or **Approve for me**, where it sends your query to an agent without asking.

ADD IMAGE

3. Lets ask a question. Paste the question below into the chat and send it. If you have **Ask for approval** selected, once Agent Hub chooses the epxnese agent, you will have to approve its use. For users without deep knowledge of avaiabale agents, **Approve for me** is the best option.

    ```text
    <copy>
    Review Maya Chen's expenses dated October 6, 2026 using INITIAL evidence. Show an interactive review dashboard.
    </copy>
    ```

ADD IMAGE

4. After a few minutes, Agent Hub will give a response. Select the arrow next to ___ to view the steps taken to generate the answer, including routing the task to the agent and the agent processing the question.

ADD IMAGE

4. Stay in the same chat. This time, ask for monthly spending across all employees.

    ```text
    <copy>
    Show a dashboard of monthly claimed spending for all employees from May 1 through October 31, 2026 using INITIAL evidence.
    </copy>
    ```

ADD IMAGE

5. Notice how the output from the two queries includes tables/charts. This rich output is generated using the A2UI protocol. 

ADD IMAGE

6. Select the plus icon in the top corner next to **New Chat**. In the fresh chat ask the following question. The Agent Hub should route the request to the weekly business review agent.

    ```text
    <copy>
    Show an interactive dashboard for the North America Enterprise weekly business review for the week of July 27, 2026.
    </copy>
    ```

ADD IMAGE

7. Review the output, again generated using the A2UI protocol.

ADD IMAGE

8. Optionally continue asking questions. You can use the following example questions:
TODO add example queries for both agents.


## Task 2: Explore Agent Hub

1. On the sidebar of Agent Hub, select **Registry**. 

2. On the **Agents** tab you can view all registered agents you have access to use in Agent Hub. On the **Topics** tab you can group agents into topics, and give users access to topics, rather than managing access to individual agents. This is a useful way to organize access for different personas that will be using the Agent Hub. For example, the weekly business review agent could be placed alongside other agents in a topic called **Executive Review** that contains all agents used by management to review the business.

ADD IMAGE

3. In the bottom corner, select your username then **Administration**.

ADD IMAGE

4. As an Agent Hub administrator, you can manage settings for the orchestrator model, which is the model used to delegate questions to the correct agent for the job. You can choose the model used by the orchestrator, and the region it is called from. You can also set guardrails for the orchestrator and set permissions related to the Topics feature. 

ADD IMAGE

5. You have now completed this LiveLab workshop! Feel free to continue exploring these features of AIDP by calling the agents you created, or experimenting with creating new agents.

ADD IMAGE

## Learn More

- [Open Agent Hub from AI Data Platform](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/open-agent-hub-from-ai-data-platform.html)
- [Select an agent for a chat](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/select-agent.html)
- [Understand the Agent Hub access model](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/agent-hub-access-model.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
