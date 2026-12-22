# Build the Weekly Business Review Agent in the Code Editor

## Introduction

In this lab, you’ll configure a Python agent that answers questions about Enterprise sales using the Code Builder in AIDP. The code builder allows you the freedom to develop a custom agent in Python, or import and deploy an agent that you have already created.

Estimated Time: 30–40 minutes

### Objectives

- Create a Code Builder project and configure it to run in the reservation location.
- Check the agent’s answers for two reporting weeks and for a week outside the data.

### Prerequisites

- Completion of previous labs.
- Have your reservation’s compartment name and access to the workspace’s AI compute.

## Task 1: Create the Agent and Upload Its Files

1. In your workspace, select **Agents** in the sidebar.

    ![Agents page with the Create button above the list of projects](images/agents-workspace.jpg)

2. Select **Create**. Enter **WeeklyBusinessReview** for **Name**. For **Description**, enter **Review weekly Enterprise sales pipeline and customer renewal risk by region.** Choose **Code builder**.

    ![Create Agent project with the weekly review project name](images/name-weekly-agent.jpg)

3. Under **Code folder setup**, choose **Create New** and select **Browse**. Expand your workspace, select **Shared**, then choose **Select**. In **Create folder in /Workspace/Shared**, keep the suggested name **WeeklyBusinessReview** and select **Create**. Confirm the project form shows **/Workspace/Shared/WeeklyBusinessReview**. AIDP packages the contents of this folder for deployment.

    ![Create folder dialog with WeeklyBusinessReview as the suggested name](images/weekly-create-folder.jpg)

    Under **AI Compute (optional)**, choose **workshop\_ai\_compute**, then select **Create**.

    ![Completed Code Builder form with the agent’s folder and AI compute](images/weekly-project-configured.jpg)

4. Download the [Lab 3 agent project ZIP](files/lab-3-agent-project.zip?download=1) and unzip it. From the agent project, select the upload icon. Choose **Drop a file here or click to browse**, select both **agent.py** and **requirements.txt**, and select **Upload**.

    ![Upload icon highlighted in the Code Builder toolbar](images/upload-files.png)

    ![Upload dialog with the Python agent and requirements file](images/weekly-upload-files.jpg)

5. Choose **Set entry file**, select **agent.py**, and confirm. Choose **Set dependencies file**, select **requirements.txt**, and confirm. Check for **Entry** beside the Python file and **Deps** beside the requirements file.

    ![Set entry file and Set dependencies file buttons highlighted in the Code Builder toolbar](images/set-files.png)

    ![Workspace file tree with the Entry and Deps badges](images/weekly-file-badges.jpg)

## Task 2: Connect the Agent to the Reservation AIDP Instance

1. Select **agent.py** in the file tree. At the top of the file, locate **COMPARTMENT\_OCID** and **SPARK\_COMPUTE\_KEY**. You will replace the entire example value inside each pair of quotes, including the angle brackets. Use the following steps to locate the values to fill in.

    ![Python editor showing the two values to replace](images/code-placeholders.jpg)

2. Return to your reservation details in LiveLabs. Under **View Login Info** find the **Compartment OCID** and copy it. Return to the Python editor and paste that value into **COMPARTMENT\_OCID**. A compartment OCID begins with **ocid1.compartment.**.

    ![OCI Resource Explorer showing the reservation compartment and its OCID field](images/compartment-ocid.png)

3. In AIDP, open your workspace’s **Compute** page. On **Clusters**, select **workshop\_compute**. Open **Details** and copy the **Id** under **General information**. Return to **agent.py** and paste it into **SPARK\_COMPUTE\_KEY**.

    ![Spark cluster details with the Id field under General information](images/weekly-spark-id.jpg)

4. Check **MODEL\_ID** and **MODEL\_REGION**. The supplied values are **google.gemini-2.5-flash** and **us-chicago-1**. If you used another accessible model and region in Lab 2, set both values for that selection. Save your edits.

    ![Model ID and region in the Python agent](images/weekly-model-settings.jpg)

5. Lets review what different sections of the code do. Find **INTENT** in the file. It asks the model for a view, a region, and a week. For example, a question about APAC Enterprise maps to the sales region **APAC**.

    ![Agent instructions for interpreting a weekly sales question](images/weekly-intent.jpg)

6. Find **REVIEW\_SQL**. It reads both tables for the selected region and week. A request for the latest week uses the most recent available snapshot for that region.

    ![Spark query selecting the reporting scope and its sales records](images/weekly-review-sql.jpg)

7. Find **summarize**. Python adds the four pipeline stages, including **Closed Won**, and counts the opportunities. For at-risk annual recurring revenue (ARR), it adds the renewal amounts for accounts rated **Medium** or **High**.

    ![Python calculation of pipeline, opportunities, and at-risk renewal ARR](images/weekly-summarize.jpg)

8. In **display\_review**, find the text summary and interactive dashboard. The overview shows pipeline by stage. The renewal view shows the accounts behind the at-risk amount.

    ![Code that presents the weekly sales overview and renewal details](images/weekly-display-review.jpg)

## Task 3: Test the Agent in the Playground

1. With **agent.py** open, select **Run Code**. This checks the Spark query using the latest North America week. Expect **August 3–9, 2026**, **USD 11,240,000** in pipeline, **22 opportunities**, and **USD 3,750,000** in at-risk renewal ARR. If the query fails, check the Spark cluster ID, its state, and the two table names before continuing.

    ![Example Run Code output for the latest North America week](images/weekly-run-code.jpg)

    If **Running command…** clears and **Output** stays empty, open **Playground** and ask **Show the latest North America Enterprise weekly business review.** Check the same three figures in the reply. A blank output pane does not confirm the test.

2. Open **Playground**. Wait for the test deployment, then select **Create New Session** beside the session selector and send the question below.

    ```text
    <copy>
    Show the APAC Enterprise weekly business review for July 27 to August 2, 2026.
    </copy>
    ```

    ![APAC weekly overview question in the Playground](images/weekly-apac-question.jpg)

3. Check the reporting dates and the figures. For July 27–August 2, APAC has **USD 5,750,000** in pipeline, **13 opportunities**, and **USD 4,050,000** in at-risk renewals.

    ![APAC overview with pipeline, opportunity count, and renewal exposure](images/apac-july-playground.jpg)

4. In the same chat, ask for the accounts behind that exposure. Include the region and week in each follow-up.

    ```text
    <copy>
    Review renewal risk for APAC Enterprise for the week of July 27, 2026.
    </copy>
    ```

    Check for **Account G** at **USD 2,600,000** and **Account E** at **USD 1,450,000**. Together they account for the full USD 4,050,000.

    ![July APAC renewal detail with Account G and Account E](images/apac-july-renewal-accounts.jpg)

5. Ask the same question for the next week.

    ```text
    <copy>
    Review renewal risk for APAC Enterprise for the week of August 3, 2026.
    </copy>
    ```

    Only **Account G** remains at risk, at **USD 2,600,000**. The drop is **USD 1,450,000**, the amount associated with Account E in July.

    ![August Playground reply listing Account G and USD 2.60 million at risk](images/apac-august-playground.jpg)

6. Ask for a week outside the dataset.

    ```text
    <copy>
    Show the APAC review for the week of October 5, 2026.
    </copy>
    ```

    Expect a **No snapshot** response listing the available regions and weeks. The workshop tables contain July 27 and August 3 for APAC, EMEA, and North America. An October pipeline amount would be an incorrect answer.

    ![The Playground reports no October snapshot and lists all six available region and week combinations](images/no-october-snapshot.jpg)

## Learn More

- [Create agents in Oracle AI Data Platform](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-creation.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
