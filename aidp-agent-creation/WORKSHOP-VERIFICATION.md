# Workshop audit and verification

## December 4 catalog revision

The v1 draft uses one standard catalog, `agent_data_assets`, with separate `acme_expenses` and `sales_review` schemas. The screenshots and December 3 reservation results below come from the previous draft. Live testing of the new catalog layout is pending.

All six learner pages passed the LiveLabs Markdown and manifest checks. The local links resolve. The two Visual Builder SQL queries and both optional notebook cells differ from the previous draft only in their table paths. The weekly agent compiles, and its Spark query and SQL tool configuration both point to `agent_data_assets.sales_review`. Checks against the four packaged Parquet files reproduced the documented table counts, expense snapshot totals, and all six weekly sales results.

## December 3 language and technical audit

The December 3, 2026 edit covers the introduction, setup, and four hands-on labs. The AIDP Essentials reservation and workflow labs provided the voice reference. The revised steps use the same pattern. They start from a named screen, give the learner an action, and point to the result that explains why it mattered.

| Where | What changed |
| --- | --- |
| Introduction and setup | The introduction follows the AIDP features from Master Catalog to Agent Hub. Setup now explains which names the SQL depends on, where to find the reservation-specific IDs, and when the learner can go straight to Lab 1. Uploading the four tables is the core path. The notebook is optional. |
| Visual Builder | Each long configuration block names the field where it belongs. The guide explains how placeholders become inputs, which page number fields need **Integer**, and which results to look for. The formatter’s canvas label and callable tool name are identified separately. |
| Expense examples | The USD 245.00 belongs to Maya’s whole lodging claim. The open question concerns the upgrade preapproval. For Jordan, the two USD 40.00 meals share one USD 5.00 excess. The review asks the learner to follow those facts from the SQL rows to the policy and the email draft. |
| Code Editor | The model interprets a typed question, Spark retrieves stage and account rows, and Python calculates the metrics. **Run Code** exercises the direct Spark path. The first Playground question also exercises model inference. The stage chart belongs to the pipeline overview. The renewal view adds account reasons and days to renewal. |
| AI Registry and Agent Hub | The instructions distinguish workspace project names from card names and show where to match the deployment ID. The Hub exercises explain which selections a dashboard button carries forward and which values to include in a typed follow-up. [Oracle agent deployment](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-deployment.html) · [AI Registry permissions](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/permissions-model.html) · [Selecting an agent in Hub](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidah/select-agent.html) |

### Checks for the revised draft

- Read all four packaged Parquet files. Both expense snapshots contain 5,000 claims totaling USD 568,394.55 each. The September and top-ten figures, the individual claim examples, and all six weekly reference rows matched. The nine rule IDs and the receipt, timing, meal, and hotel approval rules were checked against the supplied policy PDF.
- Compared the revised guide with the saved visual configuration from LL260149. Both model prompts, both executable SQL queries, all 19 generated parameter definitions, the model settings, and the five tool connections matched. The edit to the claims SQL is a comment describing which employee’s meals it groups. [Oracle agent creation](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-creation.html) · [Oracle knowledge bases](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/knowledge-bases.html)
- Exercised the packaged weekly agent’s calculations and rendering locally with its two sales files. Both views matched for each of the six region-and-week combinations in text and dashboard form. The unavailable-week response and the region and week carried by the dashboard controls also matched.
- All six learner pages passed the LiveLabs structure and Markdown checks. In Chrome, the Oracle LiveLabs preview showed 47 distinct screenshots, eight download links, and 24 Copy controls. Each control’s text matched its source. Three existing Playground questions now have Copy buttons of their own. The rebuilt ZIP was compared with the editable project file by file.

**Voice and clarity.** The manual editorial rating is 4/5 across the six pages. Lab 1 still takes the most attention because learners configure 19 inputs across three tools. Each group now sits beside the action that creates it and the result to try. The automated prose scores ranged from 0/5 for Visual Builder to 3/5 for the introduction and Code Editor. That check reads whole Markdown files, including SQL, required model instructions, and settings tables. It also deducts points for contractions used in the Essentials walkthrough.

**Live coverage.** This editorial pass used the recorded reservation walkthrough below for Workbench and Hub behavior. A fresh learner entering every long visual setting through the browser remains unverified. The earlier walkthrough saved part of that configuration through the signed AIDP API and then exercised the configured agent in the browser.

## Reservation walkthrough

On December 3, 2026, the walkthrough used the LiveLabs reservation LL260149 in UK South (London). The learner-facing instructions use the assigned reservation’s compartment and Spark cluster ID. The registered agents used the Chicago OCI Generative AI endpoint.

### Environment and data

| Learner action | Observed result |
| --- | --- |
| Find Workbench | The reservation's **View Login Info** dialog offered **Launch OCI**. The active instance link in **AI Data Platform instances** opened Workbench. |
| Select compute | The reservation exposed `Lab_workspace`, an active `workshop_compute` Spark cluster, and active `workshop_ai_compute`. **Details** → **General information** showed the Spark cluster Id. OCI **Resource Explorer** showed the instance's containing compartment OCID. |
| Import workshop data | Workbench created a standard catalog, two schemas, a managed policy volume and four managed Parquet tables. Each upload displayed a data preview. All four table creation operations succeeded. |
| Ingest the policy | The PDF appeared in the managed volume. The ingestion job using `MULTILINGUAL_E5_SMALL` and 500-character chunks with 75-character overlap succeeded with **1 added, 0 modified, 0 deleted**. |
| Reconcile the expense data in Spark | The notebook returned **10,000** expense rows and **100** employees. Both INITIAL and VERIFIED contained **5,000** distinct claims totaling **USD 568,394.55** each. |
| Reconcile the sales data in Spark | The same notebook returned **24** pipeline rows and **14** renewal rows. Its second cell reproduced all six regional rows in the setup guide, including July APAC at **USD 4.05 million** at risk and August APAC at **USD 2.60 million**. |

### Agent builds and use

In Chrome, the visual build included creating the project, placing the seven nodes, making all six connections, selecting the policy knowledge base and installing the formatter ZIP. The longer executor instructions, SQL queries and parameter schemas, remaining tool settings, and card metadata were saved through the signed AIDP API and read back. In a fresh SQL node, pasting the two learner queries generated five and ten parameters respectively. The page number initially appeared as String and was configured as Integer in the workshop tools. The editable executor instruction field was confirmed in the visual editor. The temporary SQL node was removed and the original seven nodes and six connections were checked against the deployed configuration. Final read-back confirmed the saved diagram matched the deployed version and both test and production were active. The browser tests below ran against that configured project. The weekly code project used the learner files, configured with this reservation's two identifiers.

| Learner action | Observed result |
| --- | --- |
| Test the expense claims SQL tool | The visual editor returned **7 rows and 34 columns** for E100 in October 2026 using INITIAL. The seven claims totaled **USD 565.00**. The two October 6 meals appeared together in the meal-day calculation. |
| Test the policy tool | The focused MEAL-01 query retrieved the **USD 75 per person per calendar day** rule including tips. The passages included the nine workshop rule IDs, effective date, and source paths ending in `acme-expense-policy.pdf#chunk_` plus a number. |
| Run the weekly code project | Run Code returned the August North America snapshot with **USD 11.24 million** pipeline, **22** opportunities and **USD 3.75 million** at-risk annual recurring revenue. APAC overview, renewal detail, and an unavailable week were exercised in the Playground. |
| Deploy and register | Both deployed agents appeared as separate cards in Workbench AI Registry and in the reservation user's Agent Hub. The registry and deployment URLs carried matching agent identifiers. |
| Use the weekly dashboard | A fresh Hub chat produced the interactive North America dashboard. Changing the region and selecting the renewal drill-down showed Accounts G and E in July APAC. Changing the week showed only Account G in August. A typed request with the complete scope restored July. |
| Run the visual Playground | The E100 INITIAL request called the claims SQL tool, policy retrieval, the draft prompt, and the formatter. The answer covered all seven claims and included a single unsent draft. |
| Use the expense agent in Hub | The monthly dashboard returned six months, 5,000 claims and USD 568,394.55. September contained 982 claims and USD 111,062.07. Maya Chen’s October 6 review showed claim X2026-00287, USD 245.00 and a request for evidence of hotel-upgrade preapproval under LODGE-01. |
| Inspect a multi-page review | For E2000 in October using INITIAL, the claims SQL Test returned 20 rows on page one and eight on page two. Both pages reported the same USD 3,988.74 scope total. The full agent review also returned 28 claims and 115 rule checks. |
| Compare evidence snapshots | In two independent SQL tool runs, C1004 for October 10 returned USD 240.00 in both snapshots. INITIAL showed UNKNOWN with an empty approval reference. VERIFIED showed APPROVED with reference APR-2026-1004. |
| Run the formatter and email prompt independently | The formatter accepted the PREVIEW input and returned its A2UI example. The prompt returned an unsent draft for Maya's synthetic address, with the lodging claim, policy source and request for upgrade preapproval. |
| Check employee and spending questions | The standalone overview returned 5,000 claims, USD 568,394.55 and 100 employees. The directory resolved Maya Chen to E2000. A fresh standalone Test returned two rows for Alex Morgan, E2008 and E2009. The deployed Hub agent asked which employee to review. The top-ten dashboard reconciled the displayed subset to 670 claims and USD 90,438.32. |

### What to expect during delivery

- Hub can report **Chat runtime error** before an agent's backend run finishes. In two expense chats, reopening the original conversation after the run completed displayed the finished dashboard. The guide gives that recovery path. The weekly missing-period prompt also returned the six available reporting scopes on retry.
- Workbench’s SQL **Test** panel can retain an earlier result when a subsequent request fails. The input above the grid can already show the new name. Closing and reopening the tool produced both Alex Morgan records after the panel had retained Maya’s earlier row. The standalone monthly Test reported a fetch error on repeated submissions, including a fresh panel. The learner route checks the monthly query through the agent; its Hub dashboard returned all six groups and their exact totals.
- One optional Casey Morgan draft described an unknown receipt as missing. The structured result showed UNKNOWN. The exercise has learners compare the draft with the source and correct this distinction before using it.
- The original full-month snapshot comparison could produce an answer without retrieving both snapshots in the same turn. The revised exercise checks the two October 10 source rows and asks for a focused C1004 comparison. The focused agent trace showed two claims SQL calls followed by policy retrieval.
- Verification took place in one reservation. The source data are synthetic. The time estimates cover a learner walkthrough and exclude variable compute, inference and deployment waits.

### Workshop preview and package

Chrome loaded the Oracle LiveLabs sandbox entry page and all six entries from its manifest. The review expanded every task, scrolled images into view and compared the rendered copy blocks with their source. The eight downloadable files matched the project files byte for byte. The external documentation and loader links also returned successfully. The six learner pages passed the LiveLabs structural and Markdown checks.

The distributed screenshots come from this reservation. The ZIP was tested for integrity and compared file by file with the editable project.
