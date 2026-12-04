# Access AIDP and Prepare Data

## Introduction

In this lab, you’ll access your AI Data Platform instance then prepare the data your agents will use.

Estimated Time: 30 minutes

### Objectives

- Access your AIDP instance
- Find the workspace, AI compute, and Spark cluster.
- Create the `agent_data_assets` standard catalog with the `acme_expenses` and `sales_review` schemas.
- Upload the expense claims, employee directory, pipeline, and renewal records as managed tables.
- Add the ACME policy to a knowledge base and check that Workbench indexed the PDF.

### Prerequisites

- An active LiveLabs reservation.

## Task 1: Nagivate to and access your AIDP instance

1. Open your LiveLabs reservation and select **View Login Info**. Keep this tab open for your assigned region, compartment, and username.

ADD IMAGE

2. In **Reservation Information**, select **Launch OCI** and sign in with the reservation account. In the Console header, select your assigned region.

ADD IMAGE

3. In the Console search box, enter `AI Data Platform` and open **AI Data Platform**. The **AI Data Platform instances** page lists the instances in the selected region and compartment.
ADD IMAGE


4. Select the **Compartment** filter. Search for your assigned compartment and select it. This compartment name is found in your reservation's login info.

    ![OCI instance list filtered to the assigned reservation compartment](images/instance-list.jpg)

5. Select the instance name to open it. If prompted, sign in with your reservation account. If your instance does not appear, compare the region and compartment with **View Login Info** to make sure they match exactly.

ADD IMAGE

## Task 2: Review the Provided Workspace and Compute

1. Navigate to the workspace provided in your instance by selecting the workspaces drowdown then choosing **lab_workspace**.

ADD IMAGE

2. In the workspace, select the **Compute** tab. You should see a running cluster called **workshop_compute**. Select the **AI Compute** tab, you should see a running compute called **workshop\_ai\_compute**. If either of them is in a stopped state, start them.

    ![Active workshop_ai_compute in the AI Compute tab](images/ai-compute.jpg)


This provided workspace and its compute are what you will use in this workshop. You do have have permissions to create other workspaces or compute.

## Task 3: Create the Workshop Catalog and Schemas

Click here to download the files you will use to populate the Master Catalog with data. You will create a single catalog, in which there will be separate schemas for data assoicated with the two agents you will create.

1. In AIDP, open the **Master catalog** from the sidebar. A default catalog exists here already

    ![Standard catalog creation form with name and description fields](images/create-catalog.jpg)

2. select **Create catalog** and enter `agent_data_assets` for **Catalog name**. Add a description such as `Expense and sales data for the agent workshop.` Keep **Standard catalog** selected. Leave **Compartment (optional)** empty to use the instance’s compartment, then select **Create**.

ADD IMAGE

3. When `agent_data_assets` shows **Active**, open it and select **Create schema**. Name the schema `acme_expenses`, add a description such as `Expense claims, employee directory, and policy documents.`, and select **Create**.

    ![Create schema form with name and description fields](images/create-schema.jpg)

4. Return to `agent_data_assets` and select **Create schema** again. Name the second schema `sales_review`, add a description such as `Weekly sales pipeline and renewal data.`, and select **Create**. Confirm that you can see both the `acme_expenses` and `sales_review` schema.

ADD IMAGE

## Task 4: Create the Expenses and Employees Tables

1. From within the `agent_data_assets` catalog, select the `acme_expenses` schema. Choose **Add to schema**, then **Table**.

ADD IMAGE

2. Set **Table type** to **Managed** and **Managed table data format** to **Parquet**.

ADD IMAGE

3. Select the file-drop area and choose `expenses.parquet`. When **Table preview** opens, review to to ensure the formatting looks correct

ADD IMAGE

4. Enter `expenses` for **Table name** and a description such as `Expense data.` Leave the table properties at their defaults and select **Create**.

    ![Create a managed Parquet table from the prepared expense file](images/expenses-import.jpg)

5. In the schema, select **Tables**. Wait until `expenses` is **Active**, then select its name. On the **Columns** tab review the columns and their data types.

    ![Columns for the managed expenses table, including date and decimal data types](images/expense-columns.jpg)

6. Return to the `acme_expenses` schema and repeat the previous steps with `employees.parquet`. Name the table `employees` and use a description such as `Employee directory.` Upload the file and set the table format to **Parquet**. Review the preview and create the table if it looks properly formatted.

ADD IMAGE

7. Under **Tables**, make sure `expenses` and `employees` appear.

ADD IMAGE

## Task 5: Create and Populate the Policy Knowledge Base

1. Return to the `acme_expenses` schema page. Select **Add to schema**, then **Volume**. Name the volume `policy_documents` and give it a description such as `Expense policy document.` Keep **Managed** selected and select **Create**.

    ![Create a managed policy_documents volume](images/create-volume.jpg)

2. Select **Volumes** to view the one you just created. You should see `policy_documents`, select it.

3. Select the plus icon, then **Upload**. In the **Upload file(s)** dialog, keep **File(s)** selected. Click **Drop a file here or click to browse** and choose `acme-expense-policy.pdf`. Select **Upload**, then confirm that the PDF appears in the volume.

    ![The policy PDF listed under Folders and Files in the managed volume](images/policy-file.jpg)

4. Return to the `acme_expenses` schema. Select **Add to schema**, then **Knowledge base**.

5. Name the knowledge base `expense_policy` and add a description such as `Contains vectorized expense policies.` Expand **Advanced settings (optional)** and use the settings below.

    | Setting | Value |
    | --- | --- |
    | Workspace for compute | Your provided workspace, `lab_workspace` |
    | Cluster used for ingestion | Your provided Spark cluster, `workshop_compute` |
    | Embedding model | `ALL_MINILM_L12_V2` |
    | Chunk size | `500` characters |
    | Chunk overlap | `75` characters |

    ![Knowledge-base name, embedding model, and chunk settings](images/knowledge-base-settings.jpg)

6. Select **Create**. Select **Knowledge Bases** to view it. Wait for it to enter an active state **Active**, then open `expense_policy`.

7. One the **Data Source** tab, select the plus icon. Expand `agent_data_assets` → `acme_expenses` → **Volumes** using the drop down arrows. Select `policy_documents`.

8. Choose the same workspace and Spark cluster as in step 4. Leave the file filters untouched. Leave **Start ingestion job on add** selected and choose **Add**.

    ![Policy volume selected with the ingestion cluster, PDF filter and automatic ingestion enabled](images/policy-data-source.jpg)

9. On the **Data Source** tab, select `policy_documents` and open **Job runs**. When **Status** reads **Succeeded**, look at **Files added**. The first run on the supplied PDF should show `1`.

    It can take a moment for the job to appear. If **Job runs** is empty or reports that it can’t find the resource, reopen it from **Data Source** after a short wait.

    ![Completed ingestion job with Succeeded status and one file added](images/ingestion-succeeded.jpg)

    The expense agent will now be able to search the vectorized policy policy for a passage, such as the rule on hotel upgrades.

## Task 6: Create the Weekly Business Review Tables

1. Return to the `agent_data_assets` catalog and open the `sales_review` schema.

2. Select **Add to schema** and **Table**. Choose **Managed** and **Parquet**, then upload `pipeline_by_stage.parquet`. When the preview shows the stage, pipeline amount, and opportunity count properly, enter `pipeline_by_stage` for **Table name**. Add a description and select **Create**.

4. Repeat the same table creation process with `renewal_accounts.parquet`, using **Managed** and **Parquet** again. This time the preview shows accounts, annual recurring revenue (ARR), and risk levels. Name the table `renewal_accounts`, add a description, and select **Create**.

    ![Create table preview for renewal accounts with Managed and Parquet selected](images/renewals-import.jpg)

5. Open the **Tables** tab and wait for both names to become **Active**. Open each table's **Columns** tab to review them.

    ![The two active weekly review tables in the sales_review schema](images/sales-tables.jpg)

    With both schemas populated and the expense policy indexed, you’re ready to build your agents

## Task 7: Inspect the Uploaded Data in a New Notebook (Optional)

1. Select your workspace name in the left navigation to open its file list. On the workspace page, choose **Create** then **Notebook**. This will open a new notebook. Double-click the title, enter `Check_Agent_Data`, and press **Enter**.

ADD IMAGE

2. Choose **Cluster** → **Attach existing cluster** → **workshop_compute**. Wait until the notebook header shows the cluster name and **(Active)**. Select the first Python cell.

ADD IMAGE

3. Select **Copy** on the code below, paste it into the cell, and select the cell’s play button. This code counts the rows in each table then totals the expenses in each snapshot.

    ```python
    <copy>
    for table_name in [
        "agent_data_assets.acme_expenses.expenses",
        "agent_data_assets.acme_expenses.employees",
        "agent_data_assets.sales_review.pipeline_by_stage",
        "agent_data_assets.sales_review.renewal_accounts",
    ]:
        print(f"{table_name}: {spark.table(table_name).count():,} rows")

    spark.sql("""
        SELECT evidence_version, COUNT(DISTINCT claim_id) AS distinct_claims,
               SUM(amount) AS claimed_usd
        FROM agent_data_assets.acme_expenses.expenses
        GROUP BY evidence_version
        ORDER BY evidence_version
    """).show()
    </copy>
    ```

4. Expect **10,000** expense rows, **100** employees, **24** pipeline rows, and **14** renewal rows. The expense query should report **5,000** distinct claims and **USD 568,394.55** for each of `INITIAL` and `VERIFIED`.

    ![Notebook with the four table counts and the totals for both evidence snapshots](images/notebook-counts.jpg)

5. Select the first cell and use the plus icon to add a Python cell below it. Paste and run the query below. It totals pipeline and renewals separately, then joins those totals by week and region. This keeps each stage and account from being counted more than once.

    ```python
    <copy>
    spark.sql("""
        WITH pipeline AS (
            SELECT week_start, region, SUM(pipeline_usd) AS pipeline_usd,
                   SUM(opportunity_count) AS opportunities
            FROM agent_data_assets.sales_review.pipeline_by_stage
            GROUP BY week_start, region
        ), renewals AS (
            SELECT week_start, region,
                   SUM(CASE WHEN risk_level IN ('Medium', 'High')
                            THEN arr_usd ELSE 0 END) AS at_risk_arr_usd,
                   COUNT_IF(risk_level IN ('Medium', 'High')) AS at_risk_accounts
            FROM agent_data_assets.sales_review.renewal_accounts
            GROUP BY week_start, region
        )
        SELECT week_start, region, pipeline_usd, opportunities,
               at_risk_arr_usd, at_risk_accounts
        FROM pipeline FULL JOIN renewals USING (week_start, region)
        ORDER BY week_start, region
    """).show(truncate=False)
    </copy>
    ```

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026

