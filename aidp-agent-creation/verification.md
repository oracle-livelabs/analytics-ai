# Workshop audit and verification

Estimated Time: 10 minutes to read the verification record

### Objectives

- Identify which exercises produced learner-visible results in each reservation.
- Compare agent answers with the source records and distinguish completed exercises from open issues.

## December 15 walkthrough in US West (San Jose)

Reservation `LL49346` provided `Lab_workspace`, `workshop_compute`, and `workshop_ai_compute`. The walkthrough used the learner account, the workshop downloads, and the agents created in that workspace. The December 3 and December 6 records below describe separate reservations.

### Setup and policy ingestion

The reservation already had the catalog, expense schema, policy volume, and an empty knowledge base. The learner created the sales schema, imported all four managed tables, uploaded the supplied PDF, and selected it as the knowledge source. All four tables showed **Active**. The policy ingestion job showed **Succeeded**, with one file added, zero modified, and zero deleted. [Expense tables](environment-setup/images/active-expense-tables.jpg) · [Sales tables](environment-setup/images/active-sales-tables.jpg) · [Policy job](environment-setup/images/policy-ingestion-result.jpg)

The optional notebook repeatedly changed from **workshop_compute Attaching** to **No cluster attached**. After signing back in and attaching the active cluster again, the learner selected **Run all** and received **Session not available**. Neither cell returned output in this reservation. Independent reads of the packaged files confirmed 10,000 expense rows, 100 employees, 24 pipeline rows, and 14 renewal rows. Each expense snapshot contained 5,000 distinct claims totaling USD 568,394.55. The SQL tool and sales agent also read the reservation tables successfully. [Notebook session error](environment-setup/images/notebook-session-unavailable.jpg)

### Expense agent answers

| Exercise | Result in the reservation |
| --- | --- |
| Claims and spending SQL | The claims Test returned C1001 through C1007 for Jordan Rivera. The spending Test returned 5,000 claims, 100 employees, and USD 568,394.55. [Claims result](visual-agent/images/claims-query-result.jpg) · [Spending result](visual-agent/images/spending-test-result.jpg) |
| Maya’s October 6 review | The Playground formatter returned a chart and grid for E2000 with one USD 245 lodging claim, X2026-00287. Its receipt check confirmed an attached, itemized receipt. Its lodging check requested the existing upgrade approval or its reference. |
| Monthly spending | The Playground chat returned chart and grid data for all six months. Every monthly count and amount matched the source file. September accounted for 982 claims and USD 111,062.07 of the 5,000 claims and USD 568,394.55 in the selected snapshot. |
| Jordan’s lodging comparison | The answer identified C1004’s change from unknown preapproval to approved with reference APR-2026-1004 and cited LODGE-01. Both snapshots record USD 240 and an attached, itemized receipt. [Comparison answer](visual-agent/images/lodging-approval-comparison.jpg) |
| Alex Morgan | The agent listed E2008 and E2009, then asked which person to review. [Directory answer](visual-agent/images/alex-directory-playground.jpg) |
| Jordan’s complete review and email | With formatter 1.4.10, both the final tool output and the chat contained C1001–C1007, seven claims totaling USD 565.00, the policy ID and effective date, and a complete unsent email. The review and the draft each counted one USD 5.00 excess across the two USD 40 meals. The email requested an itemized receipt for the USD 18 taxi claim, the existing hotel upgrade approval for C1004, and clarification of itemization and cost-effectiveness for C1007. [Review and policy](visual-agent/images/jordan-validated-review.jpg) · [Actual email](visual-agent/images/jordan-validated-email.jpg) |

Earlier runs either requested evidence that was already present, omitted the amount of the meal excess, or displayed only the email after the formatter rejected escaped line breaks. The corrected package uses the checked claim evidence for both email sections, calculates the daily excess, and accepts both ordinary and escaped draft line breaks. Replaying the saved inputs and running the original question in a fresh Playground session confirmed the corrections.

The standalone policy Test returned **Internal Server Error** with both Chicago Gemini models. The standalone email Test returned **404** with Gemini Pro, Gemini Flash, and Cohere Command A. In the complete Playground run, the policy tool returned passages from ACME-EXP-2.0 (effective January 1, 2026) with references to the uploaded PDF, and the email tool returned an unsent draft. The executor and email tool used Chicago Gemini Pro. The policy response synthesizer used Chicago Gemini Flash. The standalone errors remain open. [Five-tool flow](visual-agent/images/verified-five-tool-flow.jpg)

### Weekly agent answers

The learner created the shared project folder, uploaded the two files, selected the entry and dependency files, and set the reservation-specific values. The weekly agent used Chicago Gemini Flash. The guide and ZIP retain the two values each learner must fill in. [Project files](code-agent/images/weekly-file-badges.jpg)

| Playground question | Answer checked against the sales tables |
| --- | --- |
| APAC, July 27 overview | USD 5.75 million in pipeline across 13 opportunities and USD 4.05 million at risk. [July overview](code-agent/images/apac-july-playground.jpg) |
| APAC Enterprise, July 27 renewals | Account G contributed USD 2.60 million and Account E USD 1.45 million. [July accounts](code-agent/images/apac-july-renewal-accounts.jpg) |
| APAC Enterprise, August 3 renewals | USD 5.90 million in pipeline across 13 opportunities. Only Account G remained at risk, at USD 2.60 million. [August answer](code-agent/images/apac-august-playground.jpg) |
| October 5, unavailable week | The agent explained the missing snapshot and listed all six available region-and-week combinations. [Available dates](code-agent/images/no-october-snapshot.jpg) |
| Latest North America week | August 3–9, USD 11.24 million in pipeline, 22 opportunities, and USD 3.75 million at risk across Accounts H and B. |
| North America, July 27 dashboard and plain-text follow-up | The Playground returned A2UI components for USD 10.8 million in pipeline, 21 opportunities, and USD 6.15 million at risk. Its plain-text follow-up identified A (USD 2.40 million), H (USD 1.95 million), and B (USD 1.80 million). [Plain-text answer](agent-hub/images/weekly-july-playground.jpg) |

**Run Code** briefly displayed **Running command...**, then cleared the Output panel on repeated attempts. Asking for the latest North America week in Playground returned the figures above. Lab 3 includes that fallback.

### Deployment and Agent Hub

Both agents deployed and appeared by their registered names in AI Registry. An intermediate expense redeployment returned **Internal Server Error** and left the earlier **DEPLOYED** status visible. After the signed-in learner installed formatter 1.4.10 and redeployed the original project to `workshop_ai_compute`, the production operation reported **Success**. [Registered agents](ai-registry/images/registered-expense-and-sales.jpg) · [Production notification](ai-registry/images/expense-redeployment-success.jpg)

The reservation also contains an unregistered diagnostic copy named `expense_review_validation`, created while checking whether the tool package had been saved. The workshop uses the original `expense_agent` project.

After the learner signed back in, Agent Hub opened under `LL49346-USER`. Registry showed both agents. The learner could open the agent picker, start a chat from a Registry card, open Topics (0), and inspect the profile menu. The menu offered **Profile** and **Log out**. Hub administration was unavailable to this learner. [Reservation Hub Registry](agent-hub/images/reservation-registered-agents.jpg)

Between 2:19 and 2:44 p.m. Central, all nine Hub requests ended with **Chat runtime error**. Automatic routing failed for Maya’s review, the monthly spending follow-up, and the July North America dashboard. Direct selection also failed for Maya, Alex, and the July and August APAC renewal requests. Starting **Chat** from the expense agent’s Registry card after a successful production update produced the same error for Jordan. Starting **Chat** from the weekly agent’s card and submitting the exact plain-text question that had worked in Playground failed after 1 minute 15 seconds. The completed activity panel showed no agent or tool events. Reopening Maya’s chat returned an empty log. Both agents’ production session tables showed **No available items** after the initial requests. [Expense requests](agent-hub/images/expense-chat-runtime-error.jpg) · [Weekly requests](agent-hub/images/weekly-chat-runtime-error.jpg)

The browser reported a failed signed request to the San Jose Agent Hub orchestrator’s `/agui/stream` endpoint and a separate session-history failure. These messages did not establish the underlying cause. Lab 5 provides the tested Playground route and identifies the finished Hub dashboard screenshots as December 3 examples. The orchestration model and the models configured inside each agent have separate settings. [Oracle’s model configuration guide](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/understand-agent-hub-model-configuration.html)

### Workshop files and screenshots

The LiveLabs Markdown and launcher checks passed. All 196 local references resolved. The learner preview served all three ZIP downloads with HTTP 200, and their contents matched the repository archives byte for byte. The raw data and code files also matched their ZIP members. The six learner pages contain 24 Copy controls. The new expense review, email, Hub error, Registry, and sales screenshots loaded in the rendered guide. All 169 screenshots have a longest edge of at most 1,280 pixels. A case-insensitive search of project text, filenames, extracted downloads, PDF text, Parquet values, and text recognized in every screenshot found zero occurrences of the retired product label.

### Original file and line references

At Git commit `0ef293745011`, the retired label appeared 23 times on 21 lines in six source files. The code download contained one additional copy of the Python occurrence. These line numbers refer to that commit.

| Original file, relative to the workshop folder | Lines |
| --- | --- |
| `WORKSHOP-DETAILS.md` | 19, 28 |
| `WORKSHOP-VERIFICATION.md` | 3, 5, 35, 39 (twice), 46, 47, 48, 85, 95 (twice), 97, 111, 123 |
| `code-agent/code-agent.md` | 38, 124 |
| `code-agent/files/agent.py` | 339 |
| `environment-setup/environment-setup.md` | 15 |
| `visual-agent/visual-agent.md` | 159, 181, 310 |
| `code-agent/files/lab-3-agent-project.zip` → `agent.py` | 339 |

The introductory home screenshot also used the retired label in its filename. Its current name is `introduction/images/aidp-home.jpg`.

## December 6 walkthrough in AIDP

The review began in the supplied, signed-in AIDP instance. LiveLabs reservation login and OCI instance navigation were outside this run. Both workshop computes were active. The reviewer created `agent_data_assets`, both schemas, four managed Parquet tables, the policy volume and the `expense_policy` knowledge base. The first ingestion run succeeded with one file added. Both cells ran in `Check_Agent_Data`. The first returned 10,000 expense rows, 100 employees, 24 pipeline rows and 14 renewal rows. Each expense snapshot had 5,000 distinct claims totaling USD 568,394.55. The second cell returned all six region-and-week combinations.

The reviewer created `expense_agent` and verified after reopening the project that the chat trigger, configured guardrails, and named executor remained connected. The first pass stopped at Lab 2, Task 1, step 8. The OCI model picker reported **No matches found** in all seven offered regions. Reopening the project and typing the Gemini model ID also left the field empty. The first pass ended before an agent query or deployment.

In a separate Chrome preview of the workshop, all eight download links saved files with the expected filenames and SHA-256 hashes. The December 3 agent outputs below are historical results from an earlier version.

### Resumed after the workshop permissions update

After the user updated permissions, a fresh Chrome page listed `google.gemini-2.5-pro` and `google.gemini-2.5-flash` in `us-chicago-1`. The reviewer selected Pro on the executor and confirmed that the temperature remained at `0.1`. The UI did not identify the specific permission that restored model discovery. The reviewer clicked the sample agent instructions to reveal the editable field, replaced the sample with the workshop instructions, and saved them. The context settings showed agent memory enabled, the last 40 messages retained, and the tool-output limit off. These actions completed Lab 2, Task 1. In Task 2, the claims tool used Spark SQL on `workshop_compute`. The Test returned C1001 through C1007 for E100 with INITIAL evidence and the October date range. Each row showed a scope total of USD 565.00. In Task 3, the reviewer connected the RAG tool and selected `agent_data_assets.acme_expenses.expense_policy` with Chicago Gemini Pro, a 40-document retrieval limit, temperature 0.1, and 8,192 maximum output tokens.

The MEAL-01 RAG test returned **Failed to fetch results: Internal Server Error** on two submissions. RCPT-01 returned the same error on one submission. The Test results panel stayed empty. Neither a passage nor a citation was available to check. The earlier MEAL-01 success below occurred on December 3. The current UI did not identify the failing service. Work continued with the Prompt tool. [RAG Test error](visual-agent/images/policy-test-error.jpg)

The standalone Prompt Test for Maya Chen returned an unsent draft for her synthetic address. It retained E2000, the USD 245.00 claim, the policy reference, and the request for preapproval on X2026-00287. The Prompt received a completed assessment directly. This confirmed the configured model could generate that draft independently of policy retrieval. [Prompt output](visual-agent/images/test-prompt-draft.jpg)

The expense overview SQL Test used the recorded ten defaults on `workshop_compute` with a 25-row limit. After several minutes it returned **Failed to fetch results** and a blank result panel. The independent notebook and data checks establish the expected totals. The Test did not identify a cause. The custom tool ZIP loaded version 1.4.6 of `expense_review_dashboard`, and its PREVIEW test returned A2UI chart and grid instructions for two claims totaling USD 80.00. The canvas showed all five tools connected when the reviewer entered the Playground. [Overview error](visual-agent/images/expense-overview-test-error.jpg) · [Formatter Test](visual-agent/images/formatter-test.jpg)

Jordan’s October INITIAL review in the Playground called all four expected tools, including a successful policy retrieval. Its trace showed `expense_db.tool`, `expense_policy_db.tool`, `review_response.tool`, and `expense_dashboard.tool`. The displayed response cited the policy and gave seven claims totaling USD 565.00. The formatter returned `[INVALID_CONFIG]` for missing `rows` and `policy_source`. Both fields had been nested under `findings` instead of placed at the top level. Reopening the original stored response confirmed it still ended mid-ID at `C10` and contained no employee email. [Stored response](visual-agent/images/jordan-incomplete-review.jpg) [Current trace](visual-agent/images/initial-review-trace.jpg)

The focused October 10 comparison passed. Two claims SQL calls ran in sequence for INITIAL and VERIFIED, followed by policy retrieval. Claim C1004 was USD 240.00 in both snapshots. The answer identified the change from UNKNOWN with no reference to APPROVED with `APR-2026-1004`, and cited the LODGE-01 source. [Comparison trace and reply](visual-agent/images/compare-approval-trace.jpg)

The monthly Playground question returned A2UI chart and grid instructions for six months, 5,000 claims, and USD 568,394.55, matching the SQL result. The traced SQL input explicitly used summary mode and monthly grouping. It omitted the `search` argument, whose configured default is `ALL`. A traced formatter call returned `[TOOL_EXECUTION_ERROR] 'findings'`. The packaged summary renderer accesses the top-level `findings` key directly, so a missing key could explain that exception. The first response alone did not establish a successful formatter call. After the revised executor instructions were saved, a fresh monthly run returned A2UI and USD 568,394.55 in the formatter’s own Output without an error. [Monthly trace](visual-agent/images/monthly-spending-trace.jpg)

The optional Alex Morgan request returned “I found two employees named Alex Morgan. Which do you want to review?” The reply asked for clarification but omitted both available identifiers, E2008 and E2009. After the executor instructions were changed, a fresh request showed both Alex Morgan records, E2008 (Sales, Asia Pacific) and E2009 (Sales, Latin America), and asked the user to choose. [Directory choices](visual-agent/images/alex-directory-choices.jpg)

In the Code builder, the reviewer created `WeeklyBusinessReview` with a dedicated folder, uploaded `agent.py` and `requirements.txt`, and set their Entry and Deps badges. With the folder selected, the editor still showed an empty-project message while the tree listed both files. Selecting the Python file displayed the code and the two required placeholders. After the two runtime identifiers were supplied, Run Code returned North America for August 3–9 with USD 11.24 million pipeline, 22 opportunities, and USD 3.75 million at risk. [Run Code output](code-agent/images/weekly-run-code.jpg)

After the revised executor instructions were saved, a fresh Playground run of Jordan’s original October request produced a complete review. The formatter Output contained all seven claims totaling USD 565.00 and the full unsent employee email. C1002 and C1003 shared one USD 5.00 meal excess, and the individual checks and evidence requests matched the reference claims. The originally failed session remained incomplete. [Corrected Jordan review](visual-agent/images/jordan-corrected-review.jpg)

In the Code Playground, the agent correctly returned the APAC July 27–August 2 overview with USD 5.75 million pipeline, 13 opportunities, and USD 4.05 million at risk. Both July and August renewal questions using “APAC Enterprise” incorrectly reported no snapshot. The error echoed the parsed region including the segment Enterprise. Retesting both with the table’s region, APAC, returned July’s Account G at USD 2.60 million and Account E at USD 1.45 million, and August’s Account G alone at USD 2.60 million. October 5 correctly returned a list of all six available reporting scopes. [Overview](code-agent/images/weekly-apac-result.jpg) · [Unexpected response](code-agent/images/weekly-renewal-followup.jpg) · [Corrected July result](code-agent/images/weekly-renewal-corrected.jpg)

The reviewer configured both agent cards and deployed the expense and weekly agents on `workshop_ai_compute`. The expense Details tab showed DEPLOYED, AIDP authorization, Yourself, and three distinct URLs for chat, A2A, and agent-card discovery. Both local card previews showed the expected display names, descriptions, and distinct skills. After the selected agent card loaded, Next became available. Both registered agents appeared in the Registry, and Edit permissions was inspected and closed with Cancel. The reviewer opened Agent Hub from the AIDP Home page using the active OCI identity. [Expense deployment details](ai-registry/images/expense-deployment-details.jpg) · [Both registered agents](ai-registry/images/both-registered-agents.jpg)

### Initial Agent Hub startup failure and resumed walkthrough

The launch from AIDP and authentication with the current OCI workshop identity succeeded on the same Toronto instance. A full-screen loading indicator prevented use of the composer after the original launch, a page reload, and a separate second launch. The browser repeatedly logged “Unable to load user settings: Failed to fetch” and “identityApi getCompartment failed.” The cause remains unconfirmed. An administrator can check the user-settings service and the effective Hub compartment access of that same identity, then repeat sign-in. The initial attempt ended before any Hub prompt could be submitted. All preceding agent results came from AIDP. The workshop user and another supplied account subsequently reached a usable Hub, and the walkthrough resumed. The workshop user submitted Maya, monthly spending, and North America requests. The separate comparison used a directly selected Expense Review Agent. Browser diagnostics reported failed fetches for the Toronto agent orchestrator’s `/agui/stream` and for session history. The session did not establish a root cause or whether downstream agent computation had begun. There were six submissions for five distinct Hub questions: Maya twice, monthly spending, North America, Alex Morgan, and APAC renewal risk. All six returned no answer. Prompts were entered at approximately 22:14–22:29 Central on December 6 (04:14–04:29 UTC December 7). A signed stream request was still failing at about 04:37 UTC. Both deployments still showed DEPLOYED and both refreshed DEPLOYMENT session lists showed No available items. The following coverage uses the updated learner step numbers. [Agent Hub learner guide](agent-hub/agent-hub.md)

- **Task 1, step 1.** The active workshop session subsequently opened a usable Hub. A second supplied Hub account also loaded. The initial direct launch, reload, and relaunch had stalled at a full-page loading indicator.
- **Task 1, step 2.** The composer, approval controls, plus menu, and both registered agents in the agent picker were visible. [Approval choices](agent-hub/images/hub-chat-controls.jpg) · [Agent picker](agent-hub/images/choose-registered-agent.jpg)
- **Task 1, step 3.** With Ask for approval on, the workshop user sent Maya’s October 6 request without pinning an agent. No delegation proposal or answer appeared. The supplemental account directly selected Expense Review Agent for comparison and also logged a signed fetch error after more than eight minutes. [Maya request](agent-hub/images/maya-request.jpg)
- **Task 1, step 4.** The in-flight Thinking… chevron expanded on the weekly request. It showed no tool events. Neither a completed trace label nor Maya’s dashboard was available.
- **Task 1, step 5.** Submitted the May–October all-employee spending request in the original Maya chat. [Monthly question](agent-hub/images/monthly-followup.jpg)
- **Task 1, step 6.** No monthly chart or grid appeared. Reopening the correctly titled conversation showed an empty log or a loading state. The monthly totals above were independently verified in AIDP.
- **Task 1, step 7.** Opened a fresh chat and sent the North America July 27 weekly review prompt. The weekly agent’s AIDP Sessions screen initially showed no entries under DEPLOYMENT. [Fresh weekly request](agent-hub/images/weekly-new-chat.jpg)
- **Task 1, step 8.** The saved North America chat reopened, finished loading, and showed an empty log. No dashboard or completed response was available. Both AIDP projects still showed DEPLOYED; each refreshed DEPLOYMENT session list showed No available items after the Hub submissions.
- **Task 1, step 9.** Alex and the APAC request pinned to @Weekly Business Review Agent each showed Thinking for about eight minutes. Their saved chats reopened without answers, with history and signed-stream fetch errors. The APAC title was retained with an empty or loading log. [Explicit weekly agent](agent-hub/images/hub-selected-weekly-agent.jpg)
- **Task 2, step 1.** Opened Hub Registry from the sidebar on the workshop and supplemental accounts.
- **Task 2, step 2.** The workshop user and supplemental account could see Expense Review Agent and Weekly Business Review Agent, as well as Skills (0), Topics (0), and Add Topic. [Hub agents](agent-hub/images/hub-registry-agents.jpg) · [Topics](agent-hub/images/hub-registry-topics.jpg)
- **Task 2, step 3.** The workshop and supplemental accounts could both see Administration in the profile menu.
- **Task 2, step 4.** Both accounts opened Administration. Both saw ca-toronto-1 and a warning that the execution configuration could not load and saving would overwrite it. The workshop user’s required Model field was blank and returned “No matches found.” The supplemental account displayed google.gemini-2.5-flash. The three guardrails and Topic permissions were visible. No settings were changed. The active Hub model remains unconfirmed. [Supplemental Administration view](agent-hub/images/hub-administration-settings.jpg)
- **Task 2, step 5.** Completed the closing direct-selection exercise. A fresh conversation showed the @Weekly Business Review Agent chip before the optional APAC submission. [Selected weekly agent](agent-hub/images/hub-selected-weekly-agent.jpg)

Final isolated WebKit preview checks covered all six manifest pages, 110 distinct referenced JPEGs, 22 Copy payloads, and eight clicked downloads. Image bytes, copy text, filenames, and downloaded bytes matched the workshop source. The seven remaining image markers consist of four exempt LiveLabs access screens and the three unavailable completed Hub results for Maya, monthly spending, and the North America review. The guide uses the verified in-flight Thinking… control for progress.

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

**Live coverage.** This editorial pass used the recorded reservation walkthrough below for AIDP and Hub behavior. A fresh learner entering every long visual setting through the browser remains unverified. The earlier walkthrough saved part of that configuration through the signed AIDP API and then exercised the configured agent in the browser.

## Reservation walkthrough

On December 3, 2026, the walkthrough used the LiveLabs reservation LL260149 in UK South (London). The learner-facing instructions use the assigned reservation’s compartment and Spark cluster ID. The registered agents used the Chicago OCI Generative AI endpoint.

### Environment and data

| Learner action | Observed result |
| --- | --- |
| Find AIDP | The reservation's **View Login Info** dialog offered **Launch OCI**. The active instance link in **AI Data Platform instances** opened AIDP. |
| Select compute | The reservation exposed `Lab_workspace`, an active `workshop_compute` Spark cluster, and active `workshop_ai_compute`. **Details** → **General information** showed the Spark cluster Id. OCI **Resource Explorer** showed the instance's containing compartment OCID. |
| Import workshop data | AIDP created a standard catalog, two schemas, a managed policy volume and four managed Parquet tables. Each upload displayed a data preview. All four table creation operations succeeded. |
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
| Deploy and register | Both deployed agents appeared as separate cards in AIDP AI Registry and in the reservation user's Agent Hub. The registry and deployment URLs carried matching agent identifiers. |
| Use the weekly dashboard | A fresh Hub chat produced the interactive North America dashboard. Changing the region and selecting the renewal drill-down showed Accounts G and E in July APAC. Changing the week showed only Account G in August. A typed request with the complete scope restored July. |
| Run the visual Playground | The E100 INITIAL request called the claims SQL tool, policy retrieval, the draft prompt, and the formatter. The answer covered all seven claims and included a single unsent draft. |
| Use the expense agent in Hub | The monthly dashboard returned six months, 5,000 claims and USD 568,394.55. September contained 982 claims and USD 111,062.07. Maya Chen’s October 6 review showed claim X2026-00287, USD 245.00 and a request for evidence of hotel-upgrade preapproval under LODGE-01. |
| Inspect a multi-page review | For E2000 in October using INITIAL, the claims SQL Test returned 20 rows on page one and eight on page two. Both pages reported the same USD 3,988.74 scope total. The full agent review also returned 28 claims and 115 rule checks. |
| Compare evidence snapshots | In two independent SQL tool runs, C1004 for October 10 returned USD 240.00 in both snapshots. INITIAL showed UNKNOWN with an empty approval reference. VERIFIED showed APPROVED with reference APR-2026-1004. |
| Run the formatter and email prompt independently | The formatter accepted the PREVIEW input and returned its A2UI example. The prompt returned an unsent draft for Maya's synthetic address, with the lodging claim, policy source and request for upgrade preapproval. |
| Check employee and spending questions | The standalone overview returned 5,000 claims, USD 568,394.55 and 100 employees. The directory resolved Maya Chen to E2000. A fresh standalone Test returned two rows for Alex Morgan, E2008 and E2009. The deployed Hub agent asked which employee to review. The top-ten dashboard reconciled the displayed subset to 670 claims and USD 90,438.32. |

### What to expect during delivery

- Hub can report **Chat runtime error** before an agent's backend run finishes. In two expense chats, reopening the original conversation after the run completed displayed the finished dashboard. The guide gives that recovery path. The weekly missing-period prompt also returned the six available reporting scopes on retry.
- The SQL **Test** panel can retain an earlier result when a subsequent request fails. The input above the grid can already show the new name. Closing and reopening the tool produced both Alex Morgan records after the panel had retained Maya’s earlier row. The standalone monthly Test reported a fetch error on repeated submissions, including a fresh panel. The learner route checks the monthly query through the agent; its Hub dashboard returned all six groups and their exact totals.
- One optional Casey Morgan draft described an unknown receipt as missing. The structured result showed UNKNOWN. The exercise has learners compare the draft with the source and correct this distinction before using it.
- The original full-month snapshot comparison could produce an answer without retrieving both snapshots in the same turn. The revised exercise checks the two October 10 source rows and asks for a focused C1004 comparison. The focused agent trace showed two claims SQL calls followed by policy retrieval.
- Verification took place in one reservation. The source data are synthetic. The time estimates cover a learner walkthrough and exclude variable compute, inference and deployment waits.

### Workshop preview and package

Chrome loaded the Oracle LiveLabs sandbox entry page and all six entries from its manifest. The review expanded every task, scrolled images into view and compared the rendered copy blocks with their source. The eight downloadable files matched the project files byte for byte. The external documentation and loader links also returned successfully. The six learner pages passed the LiveLabs structural and Markdown checks.

The distributed screenshots come from this reservation. The ZIP was tested for integrity and compared file by file with the editable project.

## Acknowledgements

- **Workshop author** - Miles Novotny, Oracle Analytics Service Excellence
