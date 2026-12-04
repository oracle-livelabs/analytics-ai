# Build the Weekly Business Review Agent in the Code Editor

## Introduction

A sales manager wants to know how much pipeline a region has this week and which customer renewals need attention. In this lab, you’ll build a Weekly Business Review Agent to answer both questions using the two sales tables you uploaded during setup.

The project comes with two files. You’ll change two settings in the Python file for your reservation, upload both files, and run a sales snapshot. Then you’ll ask about APAC in the Playground and see which two accounts need attention the week of July 27.

Estimated Time: 30–40 minutes

### Objectives

- Create a project with **Code builder** and connect it to your reservation’s compute.
- Follow a question through the model, the Spark SQL query, and the Python calculation.
- Compare the agent’s figures with the sales tables and identify the accounts behind its renewal total.

### Prerequisites

- Complete **Environment and Data Setup**. Your sales tables should be `agent_data_assets.sales_review.pipeline_by_stage` (24 rows) and `agent_data_assets.sales_review.renewal_accounts` (14 rows).
- Have your setup notes handy. You’ll need your workspace and AI compute names, Spark cluster ID, and OCI Generative AI compartment OCID.

## Task 1: Prepare the agent files for your reservation

1. Download both project files into one folder on your computer. If a link opens as text, use **Save link as** and keep the filename.

    - [agent.py](files/agent.py) contains the agent, its Spark SQL query, and the command that prints the latest North America snapshot.
    - [requirements.txt](files/requirements.txt) lists the LangChain Core and LangGraph dependencies. AI compute supplies the AIDP utilities.

2. Open `agent.py` in a plain-text editor. Near the top, find the two values that start with `REPLACE_WITH`. Replace each one with the corresponding value from your setup notes, keeping the quotation marks.

    | Python setting | Reservation value |
    | --- | --- |
    | `COMPARTMENT_OCID` | The `compartmentId` you copied from OCI Resource Explorer in setup, Task 2. It starts with `ocid1.compartment.` |
    | `SPARK_COMPUTE_KEY` | The **Id** from your assigned Spark cluster’s **Details** tab, under **General information**. Use the ID even though you selected the same cluster by name in Lab 1. |

3. Find `MODEL_ID` and `MODEL_REGION`. The file pairs `google.gemini-2.5-flash` with `us-chicago-1`. From that region, the code builds the endpoint `https://inference.generativeai.us-chicago-1.oci.oraclecloud.com`. Keep the pair unless your facilitator supplies different settings for the code agent.

4. The line `CATALOG, SCHEMA = "agent_data_assets", "sales_review"` points to the sales tables from setup. Save `agent.py` and keep `requirements.txt` in the same local folder.

## Task 2: Create the project and assign its files

1. In Workbench, select your workspace name, then **Content**. Choose **Create**, then **Folder**. Name it `weekly_review_files` and select **Create**. You’ll use this workspace folder to hold the two local files you just prepared.

2. Under your workspace, select **Agents**, then **Create**. In **Create Agent project**, use `WeeklyBusinessReview` for **Name**. For the description, you can enter `Review weekly Enterprise sales pipeline and customer renewal risk by region.`

3. Select **Code builder**. Next to **Workspace location**, choose **Browse**, select `weekly_review_files`, and click **Select**. Under **AI Compute (optional)**, choose your assigned AI compute, usually `workshop_ai_compute`. The location should end in `/weekly_review_files`. Select **Create**.

    ![Create Agent project with Code builder, a dedicated workspace folder, and workshop AI compute selected](images/create-code-project.jpg)

4. Open **Development**. In the file tree, select `weekly_review_files`, then **Upload**. Leave **File(s)** selected. Use **Drop a file here or click to browse** to choose both files from your computer. Select **Upload**. If Workbench showed **Error getting Agent** when the project opened, reopen `WeeklyBusinessReview` from **Agents** to reach this tab.

5. Choose **Set entry file**, select `agent.py`, and click **Select**. Repeat with **Set dependencies file** and `requirements.txt`. Look for **Entry** beside `agent.py` and **Deps** beside `requirements.txt`. These badges tell you Workbench knows which file to run and where to find its dependencies.

## Task 3: Follow one question through the code

1. Open `agent.py` and find `INTENT`. These are the instructions for interpreting a typed question. For “Review renewal risk for APAC Enterprise for the week of July 27, 2026,” look for the three things the model needs to identify. The view is `renewals`, the region is `APAC`, and the week starts on `2026-07-27`.

2. Find `REVIEW_SQL` and look at `selected`. Spark uses the region and week to retrieve the matching sales stage and renewal account rows. If the question asks for `latest`, it picks the most recent week available for that region.

3. Now find `summarize`. This is where Python adds the pipeline amounts and opportunity counts across all four stages, including **Closed Won**. For renewal exposure, it adds the annual recurring revenue (ARR) for accounts marked **Medium** or **High** risk. Both dollar totals use US dollars.

4. In `display_review`, look for the two ways the agent presents those figures. The text response lists the reporting week, totals, and accounts. The interactive overview adds a stage chart and filters. In the renewal view, the account grid adds **Days to renewal** and **Reason**. You’ll try both views in Agent Hub.

## Task 4: Check the latest North America snapshot

1. In **Development**, select `agent.py` and choose **Run Code**. The first run can take a few minutes while AI compute prepares the dependencies. Look for the **Output** pane.

2. Find **North America Enterprise** in the output. The file’s built-in check asks Spark for the latest North America week in the tables, August 3–9, 2026. You should see these three values.

    | Output field | Expected value |
    | --- | ---: |
    | Pipeline including Closed Won | $11,240,000 |
    | Opportunities | 22 |
    | Medium and High renewal ARR | $3,750,000 |

3. Compare the output with the August 3 North America row in setup, Task 6. If the three values match, the Python file can read your tables and calculate the snapshot. Next you’ll use the Playground to check that the model can interpret a question and select a different region.

    ![Run Code output for North America showing the August reporting week, pipeline, 22 opportunities, and renewal ARR](images/run-north-america.jpg)

## Task 5: Review APAC pipeline and renewal risk in the Playground

1. Open **Playground**. On first use, you may see **Deploying** while Workbench prepares the test session. When the chat is ready, select **Create New Session** beside the session selector and send the question below.

    ```text
    <copy>
    Show the APAC Enterprise weekly business review for July 27 to August 2, 2026.
    </copy>
    ```

2. Read the reporting period at the top of the reply. For **APAC Enterprise, July 27–August 2**, the four stages add up to **$5,750,000** across **13 opportunities**. You should also see **$4,050,000** in Medium and High renewal ARR.

3. Who accounts for that $4,050,000? Ask the follow-up below in the same chat. You can phrase the question in your own words. Include the region and week each time so the answer stays on APAC. Without them, the agent may return the latest North America week.

    ```text
    <copy>
    Review renewal risk for APAC Enterprise for the week of July 27, 2026.
    </copy>
    ```

4. In **Renewal risk review**, look for these two accounts under the July APAC totals. Compare their renewal ARR with the amount at risk in the heading.

    | Account | Risk | Renewal ARR | Days to renewal | Reason |
    | --- | --- | ---: | ---: | --- |
    | Account G | Medium | $2,600,000 | 122 | Expansion delayed by integration issue |
    | Account E | Medium | $1,450,000 | 96 | Champion engagement down |

    Account G contributes $2,600,000 of the **$4,050,000** total. The reason on its row tells the sales manager what to follow up on.

    ![Playground shows the July APAC renewal review and the two accounts that contribute to the four-million-dollar exposure](images/playground-apac-renewals.jpg)

5. Ask about a week outside the available reporting periods.

    ```text
    <copy>
    Show the APAC review for the week of October 5, 2026.
    </copy>
    ```

    You should see **No snapshot for APAC, 2026-10-05**, followed by the available regions and weeks. The sales tables cover the weeks starting July 27 and August 3 for APAC, EMEA, and North America.

6. Keep `WeeklyBusinessReview` in your workspace. In **Lab 3** you’ll deploy this project alongside `expense_agent`.

### Troubleshooting

| What you see | What to check |
| --- | --- |
| Run Code is unavailable, or the output reports a missing dependency. | Select `agent.py`. Check the AI compute status and that `requirements.txt` has the **Deps** badge. After saving any changes, run the file again. |
| The run reports a Spark error or a missing table. | Compare `SPARK_COMPUTE_KEY` with the **Id** on your active Spark cluster. In **Master catalog**, check that the table names, catalog, and schema match `agent.py`. |
| Run Code succeeds and a Playground question returns an error reference. | Run Code called Spark directly. The typed question also calls the model. Check the GenAI compartment, model ID, and region, then expand the failed task and look at **Events**. Keep the error reference if your facilitator needs to investigate. |
| Playground displays **network error** or **Failed to fetch**. | Reopen the project’s **Playground** tab and select the same session. Check for a saved response with the expected reporting week and totals. If it is missing, submit the complete question again. |
| A follow-up shows North America when you wanted APAC. | Send the complete follow-up from step 3, including APAC and the reporting week. Check the region and dates at the top of the response. |

## Learn More

- [Create agents in Oracle AI Data Platform Workbench](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-creation.html)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026
