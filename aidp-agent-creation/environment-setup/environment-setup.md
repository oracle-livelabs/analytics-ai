# Access AIDP and Prepare Data

## Introduction

In this lab, you’ll access your AI Data Platform instance then prepare the data your agents will use. The files used to create the tables and volume can be downloaded [here](files/lab-1-data-and-policy.zip?download=1).

Estimated Time: 30 minutes

### Objectives

- Access your AIDP instance
- Find the workspace, AI compute, and Spark cluster.
- Create the `agent_data_assets` standard catalog with the `acme_expenses` and `sales_review` schemas.
- Upload the expense claims, employee directory, pipeline, and renewal records as managed tables.
- Add the ACME policy to a knowledge base and check that the PDF was indexed.

### Prerequisites

- An active LiveLabs reservation.

## Task 1: Access Your AIDP Instance

1. Open your LiveLabs reservation and select **View Login Info**.

    ![View Login Info link below the LiveLabs header](images/reservation-view-login.jpg)

2. In **Reservation Information**, select **Launch OCI** and sign in with the provided username and password. Keep this page open as you may need to reference the tenancy information later in the lab.

    ![Reservation Information showing Launch OCI, the masked password, and the assigned region and compartment](images/reservation-launch-oci.jpg)

    In the Console header, open the region menu and select the **Region** from your reservation. This example uses **US West (San Jose)**.

    ![OCI region menu with US West (San Jose) selected](images/oci-region-menu.jpg)

3. In the Console search box, enter `AI Data Platform`. Under **Services**, select **AI Data Platform** to open the **AI Data Platform instances** page.

    ![AI Data Platform listed under Services in the OCI search results](images/oci-service-search.jpg)

4. Under **Applied filters**, select **Compartment**. Search for the compartment listed in your reservation’s login info and select it.

    ![Compartment filter showing the matching reservation compartment under LiveLabs](images/oci-compartment-filter.jpg)

5. Select the instance name to open AIDP. If your instance does not appear, check that the region and compartment match **View Login Info**.

    ![Filtered instance list with the reservation’s active AI Data Platform instance linked under Name](images/instance-list.jpg)

    If prompted, sign in with your reservation account.

    ![AIDP Home page with the instance name in the header and Select workspace in the sidebar](images/workbench-home.jpg)

## Task 2: Review the Provided Workspace and Compute

1. In the left sidebar, open the workspace selector under **Workspace** and choose `Lab_workspace`.

    ![Workspace selector showing Lab_workspace](images/select-workspace.jpg)

2. Under **Workspace**, select **Compute**. On the **Clusters** tab, find the Spark cluster `workshop_compute`. On the **AI Compute** tab, find `workshop_ai_compute`. If either resource is stopped, start it and wait for **Active**. Use these two resources throughout the workshop.

    ![Active workshop_ai_compute in the AI Compute tab](images/ai-compute.jpg)

## Task 3: Create the Workshop Catalog and Schemas

1. In the left sidebar, select **Data**, then **Master catalog**. On the **Catalogs** tab, select **Create catalog**.

    ![Master catalog with the Create catalog button](images/master-catalog.jpg)

2. In the popup window, select the tile under **Standard catalog — organize your datasets**.

    ![Standard catalog tile in the catalog and data source chooser](images/choose-standard-catalog.jpg)

3. Enter `agent_data_assets` for **Catalog name**. Add a description such as `Expense and sales data for the agent workshop.` Leave **Compartment (optional)** empty to use the instance’s compartment, then select **Create**.

    ![Standard catalog form with agent_data_assets as the name](images/create-catalog.jpg)

4. When `agent_data_assets` shows **Active**, open it and select **Create schema**. Name the schema `acme_expenses`, add a description such as `Expense claims, employee directory, and policy documents.`, and select **Create**.

    ![Create schema form with name and description fields](images/create-schema.jpg)

5. From the `agent_data_assets` catalog, select **Create schema** again. Name the second schema `sales_review`, add a description such as `Weekly sales pipeline and renewal data.`, and select **Create**. On the **Schemas** tab, confirm that `acme_expenses` and `sales_review` both show **Active**.

    ![Schemas tab with acme_expenses and sales_review both active](images/workshop-schemas.jpg)

## Task 4: Create the Expenses and Employees Tables


Download the [Lab 1 data ZIP](files/lab-1-data-and-policy.zip?download=1) and unzip it on your computer for Tasks 4–6.

1. From within the `agent_data_assets` catalog, select the `acme_expenses` schema. Choose **Add to schema**, then **Table**.

    ![Add to schema menu with the Table option](images/add-table.jpg)

2. Keep **Table type** set to **Managed**. Change **Managed table data format** from **Delta lake** to **Parquet**.

    ![Managed table form with Parquet selected before upload](images/managed-parquet.jpg)

3. Select the file-drop area and choose `expenses.parquet`. In **Table preview**, check that the table renders correctly.

    ![Expenses preview with evidence version, claim ID, and employee ID in the first three columns](images/expenses-preview.jpg)

4. Enter `expenses` for **Table name** and a description such as `Expense data.` Leave the table properties at their defaults and select **Create**.

    ![Create a managed Parquet table from the prepared expense file](images/expenses-import.jpg)

5. In the schema, select **Tables**. Wait until `expenses` is **Active**, then select its name. On the **Columns** tab, review the table columns.

    ![Columns for the managed expenses table, including date and decimal data types](images/expense-columns.jpg)

6. From the `expenses` table’s page, select **Tables** in the breadcrumb, then `acme_expenses` to return to the schema. Repeat steps 1–4 with `employees.parquet`. In the preview ensure the table renders correctly and select **Create**.

    ![navigate from cols page](images/expense-columns-nav.jpg)

    ![Employee directory preview showing employee ID, name, and email](images/employees-import.jpg)

7. Under **Tables**, check that `expenses` and `employees` both show **Active**.

    ![Expenses and employees tables with Active status](images/expense-tables.jpg)

## Task 5: Create and Populate the Policy Knowledge Base

1. Return to the `acme_expenses` schema page. Select **Add to schema**, then **Volume**. Name the volume `policy_documents` and give it a description such as `Expense policy document.` Keep **Managed** selected and select **Create**.

    ![Add to schema menu with the Volume option](images/add-volume-menu.jpg)

    ![Create a managed policy_documents volume](images/create-volume.jpg)

2. Select **Volumes**, then open `policy_documents`.

    ![Volumes tab listing policy_documents in the acme_expenses schema](images/policy-volumes.jpg)

3. Select the plus icon, then **Upload**. In the **Upload file(s)** dialog, keep **File(s)** selected. Click **Drop a file here or click to browse** and choose `acme-expense-policy.pdf`. Select **Upload**, then confirm that the PDF appears in the volume.

    ![The policy PDF listed under Folders and Files in the managed volume](images/policy-file.jpg)

4. Return to the `acme_expenses` schema. Select **Add to schema**, then **Knowledge base**.

    ![Add to schema menu with the Knowledge base option](images/add-knowledge-base-menu.jpg)

5. Name the knowledge base `expense_policy` and add a description such as `Contains vectorized expense policies.` Expand the **Advanced settings** section to see all options and use the settings listed below.

    | Setting | Value |
    | --- | --- |
    | Workspace for compute | Your provided workspace, `Lab_workspace` |
    | Cluster used for ingestion | Your provided Spark cluster, `workshop_compute` |
    | Embedding model | `ALL_MINILM_L12_V2` |
    | Chunk size | `500` characters |
    | Chunk overlap | `75` characters |

    ![Knowledge-base name, embedding model, and chunk settings](images/knowledge-base-settings.jpg)

6. Select **Create**. Under **Knowledge Bases**, wait for `expense_policy` to show **Active**, then open it.

    ![Knowledge Bases tab showing expense_policy with Active status](images/active-policy-knowledge-base.jpg)

7. On the **Data Source** tab, select the plus icon. Expand `agent_data_assets` → `acme_expenses` → **Volumes** and select `policy_documents`.

    ![Data source picker with policy_documents selected under agent_data_assets, acme_expenses, and Volumes](images/choose-policy-volume.jpg)

8. Under **Advanced settings (optional)**, choose `Lab_workspace` and the `workshop_compute` Spark cluster. Leave all file types selected under **File filter pattern**, including **PDF**. Keep **Start ingestion job on add** selected and choose **Add**.

    ![Policy volume selected with the ingestion cluster and automatic ingestion enabled](images/policy-data-source.jpg)

9. On the **Data Source** tab, select `policy_documents` and open **Job runs**. Wait for **Status** to show **Succeeded**. For the first run on the supplied PDF, expect **Files added** to show `1`, **Files modified** to show `0`, and **Files deleted** to show `0`.

    ![Completed ingestion job with Succeeded status and one file added](images/ingestion-succeeded.jpg)

    The expense agent can now search for passages in the policy, such as the rule on hotel upgrades.

## Task 6: Create the Weekly Business Review Tables

1. Return to the `agent_data_assets` catalog and open the `sales_review` schema.

2. Select **Add to schema** and **Table**. Choose **Managed** and **Parquet**, then upload `pipeline_by_stage.parquet`. When the preview shows the stage, pipeline amount, and opportunity count properly, enter `pipeline_by_stage` for **Table name**. Add a description and select **Create**.

3. Repeat the same table creation process with `renewal_accounts.parquet`, using **Managed** and **Parquet** again. This time the preview shows accounts, annual recurring revenue (ARR), and risk levels. Name the table `renewal_accounts`, add a description, and select **Create**.

    ![Create table preview for renewal accounts with Managed and Parquet selected](images/renewals-import.jpg)

4. Under **Tables**, wait for both tables to show **Active**. Open each table’s **Columns** tab. In `pipeline_by_stage`, check that `pipeline_usd` is `BIGINT` and `opportunity_count` is `INT`. In `renewal_accounts`, check that `arr_usd` is `BIGINT` and `risk_level` is `STRING`.

    ![The two active weekly review tables in the sales_review schema](images/sales-tables.jpg)

    With both schemas populated and the expense policy indexed, you’re ready to build your agents.

## Task 7: Inspect the Uploaded Data in a New Notebook (Optional)

1. In the left sidebar, select `Lab_workspace` to open its **Content** tab. Choose **Create**, then **Notebook**. Double-click the new notebook’s title, enter `Check_Agent_Data`, and press **Enter**.

    ![Create menu on the workspace Content tab with the Notebook option](images/create-notebook.jpg)

2. Choose **Cluster** → **Attach existing cluster** → **workshop_compute**. Wait until the notebook header shows the cluster name and **(Active)**. Select the first Python cell.

    ![Attach existing cluster menu with workshop_compute available](images/attach-workshop-cluster.jpg)

3. Select **Copy** on the code below, paste it into the cell, and select **Run** in the cell. This code counts the rows in each table and totals the expenses in each snapshot.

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

5. Select **Add a new cell** below the first cell. Paste and run the query below in the new Python cell. It totals pipeline and renewals separately, then joins those totals by week and region. This keeps each stage and account from being counted more than once.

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

6. Check that the query returns six rows, one per region and week. For APAC, the week starting July 27, 2026 should have two at-risk accounts totaling USD 4,050,000. The week starting August 3 should have one at-risk account totaling USD 2,600,000.

    ![Notebook output with six weekly sales rows and the APAC at-risk amounts for July 27 and August 3](images/notebook-sales.jpg)

## Acknowledgements

- **Author** - Miles Novotny, Oracle Analytics Service Excellence
- **Last Updated By/Date** - Miles Novotny, December 2026

