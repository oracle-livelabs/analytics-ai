# Build the Weekly Business Review Agent in the Code Editor

## Introduction

Now that you have created and tested an agent in the Visual Builder, you will work through an example doing so in the code editor. In this case you are creating a Weekly Business Review Agent to answer questions about pipeline across regions.

A version of the agent is already created, so you will upload the agent.py and requirements.txt files for this agent, update values so that the agent can connect to OCI Generative AI service models, then test the agent in the playground. 

Estimated Time: 30 minutes

### Objectives

- Create an Agent with the **Code builder**.
- Test and refine it in the Playground.

### Prerequisites

- Completion of the previous labs.

## Task 1: Create the Agent and Upload Files

1. From the AIDP homepage, select **Agents** from the sidebar.

ADD IMAGE

2. Select **Create**. Name the agent `WeeklyBusinessReview` For the description, you can enter `Review weekly Enterprise sales pipeline and customer renewal risk by region.`

ADD IMAGE

3. Select **Code builder**, then select **Create**.

    ![Create Agent project with Code builder, a dedicated workspace folder, and workshop AI compute selected](images/create-code-project.jpg)

4. Download the [Lab 3 agent project ZIP](files/lab-3-agent-project.zip?download=1) and unzip it on your computer. On the project’s **Development** tab, select the **Upload** icon. Choose **Drop a file here or click to browse**, select `agent.py` and `requirements.txt` from the extracted folder, then select **Upload**.

ADD IMAGE

5. Choose **Set entry file**, select `agent.py`, and click **Select**. Repeat with **Set dependencies file** and `requirements.txt`. Look for **Entry** beside `agent.py` and **Deps** beside `requirements.txt`. These badges tell you Workbench knows which file to run and where to find its dependencies.

ADD IMAGE


## Task 2: Review Agent Code and Fill in Placeholders

1. Now to review and edit the uploaded files. Select the **Agent.py** file to view it.

ADD IMAGE

2. There are two placeholder values at the top of the code that you must add. The first is **COMPARTMENT_OCID**. You can find this value in your LiveLab reservation login details.

ADD IMAGE

3. The second is **SPARK_COMPUTE_KEY**. Find this by selecting the **Compute** tab, selecting the ____ cluster, and copying the **ID** from the **Details** tab.

ADD IMAGE

4. The agent defaults to using the `google.gemini.2.5-flash` model serving it from the `us-chicago-1` region. If this configuration did not work for you for the Visual Builder agent, update those values.

ADD IMAGE

5. Now to review the agent code. With **agent.py** open, search for the word `INTENT`. This section is the instructions for interpreting a user query.

ADD IMAGE

6. Find `REVIEW_SQL` to view the parameterized query. Spark uses the region and week to retrieve the matching sales stage and renewal account rows. If the question asks for `latest`, it picks the most recent week available for that region.

ADD IMAGE

7. Now find `summarize`. This is where Python adds the pipeline amounts and opportunity counts across all four stages, including **Closed Won**. For renewal exposure, it adds the annual recurring revenue (ARR) for accounts marked **Medium** or **High** risk.

ADD IMAGE

8. In `display_review`, look for the two ways the agent presents those figures. The text response lists the reporting week, totals, and accounts. The interactive overview adds a stage chart and filters. You’ll try both views in Agent Hub.

ADD IMAGE

## Task 4: Test the Agent in the Playground

1. With `agent.py` open, select the **Run Code** icon. This allows for agent code to be tested in an interpreter before moving to the playground.

ADD IMAGE

2. Open **Playground**. On first use, you may see **Deploying** while AIDP prepares the test session. When the chat is ready, select the **Create New Session** icon beside the session selector and send the question below.

    ```text
    <copy>
    Show the APAC Enterprise weekly business review for July 27 to August 2, 2026.
    </copy>
    ```
ADD IMAGE

3. Read the reporting period at the top of the reply. For **APAC Enterprise, July 27–August 2**, the four stages add up to **$5,750,000** across **13 opportunities**. You should also see **$4,050,000** in Medium and High renewal ARR.

ADD IMAGE

4. Who accounts for that $4,050,000? Ask the follow-up below in the same chat. You can phrase the question in your own words. Include the region and week each time so the answer stays on APAC. Without them, the agent may return the latest North America week.

    ```text
    <copy>
    Review renewal risk for APAC Enterprise for the week of July 27, 2026.
    </copy>
    ```

ADD IMAGE

5. Ask about a week outside the available reporting periods.

    ```text
    <copy>
    Show the APAC review for the week of October 5, 2026.
    </copy>
    ```

    You should see **No snapshot for APAC, 2026-10-05**, followed by the available regions and weeks. The sales tables cover the weeks starting July 27 and August 3 for APAC, EMEA, and North America.

    ADD IMAGE

6. Optionally continue testing the agent with the following queries:
TODO ADD QUERIES


## Learn More

- [Create agents in Oracle AI Data Platform Workbench](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-creation.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
