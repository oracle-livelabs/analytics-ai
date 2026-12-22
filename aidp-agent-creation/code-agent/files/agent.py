"""Weekly Business Review agent for Enterprise sales pipeline and renewal risk."""

import json
import logging
import re
from datetime import date
from uuid import uuid4

from aidputils.agents.toolkit.agent_helper import init_oci_llm, pre_invoke_setup
from aidputils.agents.toolkit.configs import AIDPToolConf, OCIAIConf
from aidputils.agents.toolkit.tool_helper import create_langgraph_tool
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END, START, MessagesState, StateGraph

# Replace the text inside each pair of quotes, including the angle brackets.
COMPARTMENT_OCID = "<PASTE YOUR GENAI COMPARTMENT OCID HERE>"
SPARK_COMPUTE_KEY = "<PASTE YOUR SPARK CLUSTER ID HERE>"

# The pipeline and renewal tables share this catalog and schema.
CATALOG, SCHEMA = "agent_data_assets", "sales_review"
MODEL_ID = "google.gemini-2.5-flash"
MODEL_REGION = "us-chicago-1"
A2UI_CATALOG = "/a2ui_specification/2.0.0/agent_hub_a2ui_custom_component_catalog.json"
TABLES = f"{CATALOG}.{SCHEMA}"
STAGE_ORDER = ("Discovery", "Proposal", "Commit", "Closed Won")

# One read per dashboard. Scope rows populate the filters. Detail rows are
# restricted in SQL to one region and week, before the agent sees them.
REVIEW_SQL = """
WITH scopes AS (
    SELECT region, week_start, week_end FROM {tables}.pipeline_by_stage
    UNION
    SELECT region, week_start, week_end FROM {tables}.renewal_accounts
), selected AS (
    SELECT * FROM scopes WHERE lower(region) = lower('{{{{region}}}}')
      AND ('{{{{week}}}}' = 'latest' OR week_start = try_cast('{{{{week}}}}' AS DATE))
    ORDER BY week_start DESC LIMIT 1
), records AS (
    SELECT 'scope' AS kind, to_json(struct(region, week_start, week_end)) AS payload FROM scopes
    UNION ALL
    SELECT 'selected', to_json(struct(region, week_start, week_end)) FROM selected
    UNION ALL
    SELECT 'stage', to_json(struct(p.stage, p.pipeline_usd, p.opportunity_count))
    FROM {tables}.pipeline_by_stage p JOIN selected USING (region, week_start, week_end)
    UNION ALL
    SELECT 'account', to_json(struct(r.account_id, r.account_name, r.arr_usd, r.risk_level,
                                     r.risk_reason, r.days_to_renewal))
    FROM {tables}.renewal_accounts r JOIN selected USING (region, week_start, week_end)
)
SELECT kind, payload, COUNT(*) OVER () AS result_count FROM records
""".format(tables=TABLES)

INTENT = """Interpret one request about Enterprise sales pipeline or account renewal risk.
Return only a JSON object with view (overview, renewals, or help), region (a name)
and week (the Monday of the requested reporting week, YYYY-MM-DD, or latest).
Preserve the current region and week unless the user changes them. Without a
previous scope use North America and latest. An explicit date range must match
one Monday-Sunday reporting week. If the user asks for another segment,
multiple regions/weeks, unsupported metrics, comparisons, or an unrelated task,
use help. Enterprise is the sales segment. Return APAC for APAC Enterprise,
EMEA for EMEA Enterprise, and North America for North America Enterprise.
When a request names another region, return that name
even if it has no snapshot. The application reports which snapshots are available.
A general business review means overview. A request focused on at-risk accounts
means renewals. Never generate SQL, business values, account names, or prose."""
HELP = ("Ask for an Enterprise weekly business review or renewal risk for one region "
        "and one reporting week. For example, ‘Show the latest North America pipeline.’")


def action_request(query, kwargs):
    """Agent Hub can send its button event as a JSON string or an object."""
    metadata = kwargs.get("metadata") or {}
    for item in (query, kwargs.get("action"), kwargs.get("userAction"), metadata):
        if isinstance(item, str):
            try:
                item = json.loads(item)
            except ValueError:
                continue
        if not isinstance(item, dict):
            continue
        for key in ("action", "userAction", "event"):
            if isinstance(item.get(key), dict):
                item = item[key]
        if "name" in item:
            return item
    return None


def event_scope(action):
    name = action.get("name")
    context = action.get("context") or {}
    if isinstance(context, list):
        context = {c["key"]: c.get("value") for c in context if isinstance(c, dict) and "key" in c}
    if name not in ("apply_review", "show_renewals", "show_overview") or not isinstance(context, dict):
        raise ValueError("Unknown dashboard action")
    def field(key):
        value = context.get(key)
        if isinstance(value, dict):
            value = value.get("literalString", value.get("valueString"))
        if isinstance(value, list):
            value = value[0] if value else None
        return value
    view = {"show_renewals": "renewals", "show_overview": "overview"}.get(name, field("view"))
    return {"view": view, "region": field("region"), "week": field("week")}


def rich_client(kwargs):
    for bag in (kwargs.get("metadata"), kwargs.get("session_variables")):
        if not isinstance(bag, dict):
            continue
        for key in ("a2uiClientCapabilities", "sessionvariables.a2uiClientCapabilities"):
            caps = bag.get(key)
            if isinstance(caps, dict) and "value" in caps:
                caps = caps["value"]
            if isinstance(caps, str):
                try:
                    caps = json.loads(caps)
                except ValueError:
                    continue
            if isinstance(caps, dict):
                versions = {str(v).lstrip("v") for v in caps.get("supportedVersions", [])}
                catalogs = caps.get("supportedCatalogIds", [])
                return "0.9" in versions and (not catalogs or A2UI_CATALOG in catalogs)
    return False


def unpack_rows(raw):
    """Unwrap the native SQL tool result and reject errors and truncated data."""
    body = json.loads(raw) if isinstance(raw, str) else raw
    for key in ("result", "structuredContent"):
        if not isinstance(body, dict) or body.get("isError") or body.get("error"):
            raise RuntimeError(f"Spark SQL tool failed: {str(body)[:480]}")
        body = body.get(key, body)
    if "rows" not in body or (body.get("debug_info") or {}).get("error"):
        raise RuntimeError(f"Spark SQL returned no row set: {str(body)[:480]}")
    records = {"scope": [], "selected": [], "stage": [], "account": []}
    rows = body["rows"]
    for row in rows:
        if isinstance(row, dict):
            row = {str(k).lower(): v for k, v in row.items()}
            kind, payload, expected = row["kind"], row["payload"], row["result_count"]
        else:
            kind, payload, expected = row
        if int(expected) != len(rows):
            raise ValueError("The Spark row limit omitted part of the review")
        records[kind].append(json.loads(payload))
    return records


def summarize(data):
    stages = data["stage"]
    accounts = data["account"]
    risks = sorted((r for r in accounts if r["risk_level"] in ("Medium", "High")),
                   key=lambda r: (-r["arr_usd"], r["account_name"]))
    metrics = [
        ("Pipeline including Closed Won", dollars(sum(s["pipeline_usd"] for s in stages)) if stages else "No snapshot"),
        ("Opportunities", str(sum(s["opportunity_count"] for s in stages)) if stages else "No snapshot"),
        ("Medium and High renewal ARR", dollars(sum(r["arr_usd"] for r in risks)) if accounts else "No snapshot"),
    ]
    return metrics, risks


def dollars(value):
    return f"${value:,.0f}"


def scope_label(scope):
    return f"{scope['region']} Enterprise · {scope['week_start']} to {scope['week_end']}"


def display_review(data, view, rich):
    scope = data["selected"][0]
    metrics, risks = summarize(data)
    stages = sorted(data["stage"], key=lambda s: (STAGE_ORDER.index(s["stage"])
                    if s["stage"] in STAGE_ORDER else len(STAGE_ORDER), s["stage"]))
    title = "Renewal risk review" if view == "renewals" else "Weekly business review"
    if not rich:
        lines = [title, scope_label(scope),
                 *(f"{name}: {value}" for name, value in metrics)]
        if view == "overview":
            lines.extend(f"{s['stage']}: {dollars(s['pipeline_usd'])}" for s in stages)
        lines.extend(f"{r['account_name']} · {r['risk_level']} · {dollars(r['arr_usd'])} · "
                     f"{r['days_to_renewal']} days · {r['risk_reason']}" for r in risks)
        if not risks:
            lines.append("No Medium or High risk accounts." if data["account"] else "No renewal snapshot.")
        return "\n".join(lines)

    components, root = [], []
    def add(key, component, **props):
        components.append({"id": key, "component": component, **props})
        return key
    def label(key, text, variant="body"):
        return add(key, "Text", text=text, variant=variant)
    def button(key, text, name, context):
        return add(key, "Button", child=label(key + "_label", text), variant="primary",
                   action={"event": {"name": name, "context": context}})
    root.append(label("title", title, "h2"))
    root.append(label("scope", scope_label(scope)))
    cards = []
    for i, (name, value) in enumerate(metrics):
        key = f"metric{i}"
        content = [label(key + "value", value, "h3"), label(key + "name", name)]
        cards.append(add(key, "Card", child=add(key + "body", "Column", children=content), weight=1))
    root.append(add("metrics", "Row", children=cards, align="stretch"))
    if view == "overview" and stages:
        items = [{"id": i, "seriesId": "Pipeline", "groupId": s["stage"], "value": s["pipeline_usd"],
                  "label": ""} for i, s in enumerate(stages, 1)]
        root.append(add("pipeline", "OAChart", type="bar", title="Pipeline by stage",
                        orientation="vertical", items=items, xAxis={"title": "Stage"},
                        yAxis={"title": "US dollars"}))
    root.append(label("accounts_title", "Accounts with Medium or High renewal risk", "h3"))
    if risks:
        columns = [("account","Account"), ("risk","Risk"), ("arr","Renewal ARR")]
        if view == "renewals":
            columns += [("days","Days to renewal"), ("reason","Reason")]
        rows = [{"id": r["account_id"], "account": r["account_name"], "risk": r["risk_level"],
                 "arr": dollars(r["arr_usd"]), "days": str(r["days_to_renewal"]), "reason": r["risk_reason"]}
                for r in risks]
        root.append(add("accounts", "OADataGrid", columns=[{"key": k, "label": v} for k,v in columns],
                        rows=rows, maxRows=min(10, len(rows))))
    else:
        root.append(label("empty", "No accounts met the risk threshold." if data["account"]
                          else "No renewal snapshot is available for this scope."))
    target = "show_overview" if view == "renewals" else "show_renewals"
    caption = "Back to pipeline" if view == "renewals" else "Review renewal risk"
    root.append(button("drill", caption, target, {"region": scope["region"], "week": scope["week_start"]}))

    controls = []
    for key, caption, values in [
        ("region", "Region", sorted({s["region"] for s in data["scope"]})),
        ("week", "Week starting", sorted({s["week_start"] for s in data["scope"]})),
    ]:
        controls.append(add(key, "OARadioSet", label=caption, direction="column",
                            options=[{"label": v, "value": v} for v in values],
                            selections={"path": "/filters/" + key}))
    root.append(add("filters", "Row", children=controls, align="start"))
    root.append(button("apply", "Apply filters", "apply_review", {
        "region": {"path": "/filters/region/0"}, "week": {"path": "/filters/week/0"}, "view": view}))
    root.append(label("sources", f"Source tables: {TABLES}.pipeline_by_stage and {TABLES}.renewal_accounts", "caption"))
    add("root", "Column", children=root, align="stretch")
    surface = "wbr-" + uuid4().hex[:12]
    operations = [
        {"createSurface": {"surfaceId": surface, "catalogId": A2UI_CATALOG, "sendDataModel": True}},
        {"updateDataModel": {"surfaceId": surface, "path": "/filters",
                             "value": {"region": [scope["region"]], "week": [scope["week_start"]]}}},
        {"updateComponents": {"surfaceId": surface, "components": components}},
    ]
    # Agent Hub's A2A transport reads these A2UI v0.9 parts from the AI message.
    parts = [{"kind": "data", "metadata": {"mimeType": "application/json+a2ui"},
              "data": {"version": "v0.9", **op}} for op in operations]
    return "A2UI\n" + json.dumps(parts, separators=(",", ":"))


class ReviewState(MessagesState):
    scope: dict
    action: dict
    rich: bool


class WeeklyBusinessReview:
    def __init__(self):
        self.graph = None

    def setup(self):
        self.model = init_oci_llm(OCIAIConf(
            model_provider="generic", model_id=MODEL_ID, compartment_id=COMPARTMENT_OCID,
            endpoint=f"https://inference.generativeai.{MODEL_REGION}.oci.oraclecloud.com",
            auth_type="remote", model_args={"temperature": 0, "max_tokens": 1024},
            guardrails_config={"policies": []}))
        self.sql = create_langgraph_tool(AIDPToolConf(
            name="weekly_review_sql", description="Read the available reporting scopes and one weekly snapshot.",
            tool_class="SQLTool", conf={
                "catalogType": "STANDARD", "catalog": CATALOG, "schema": SCHEMA,
                "clusterKey": SPARK_COMPUTE_KEY, "query": REVIEW_SQL,
                "isRowLimitEnabled": True, "maxRows": 100},
            params=[{"name": "region", "type": "string", "description": "One sales region"},
                    {"name": "week", "type": "string", "description": "Start date or latest"}]).model_dump())
        graph = StateGraph(ReviewState)
        graph.add_node("business_review", self.review)
        graph.add_edge(START, "business_review")
        graph.add_edge("business_review", END)
        self.graph = graph.compile(checkpointer=globals().get("checkpointer"))

    async def review(self, state, config):
        if state.get("action"):
            request = event_scope(state["action"])
        else:
            question = state["messages"][-1].content
            prompt = json.dumps({"current_scope": state.get("scope", {}), "question": question})
            reply = await self.model.ainvoke([SystemMessage(content=INTENT), HumanMessage(content=prompt)], config=config)
            raw = reply.content
            if isinstance(raw, list):
                raw = "".join(x.get("text", "") for x in raw if isinstance(x, dict))
            request = json.loads(re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", raw.strip()))
        view, region, week = (request.get(k) for k in ("view", "region", "week"))
        if isinstance(region, str):
            region = re.sub(r"\s+enterprise$", "", region.strip(), flags=re.IGNORECASE)
        if view not in ("overview", "renewals") or not isinstance(region, str) or not re.fullmatch(r"[\w -]{1,60}", region):
            return {"messages": [AIMessage(content=HELP)]}
        if week != "latest":
            try:
                week = date.fromisoformat(week).isoformat()
            except (ValueError, TypeError):
                return {"messages": [AIMessage(content=HELP)]}
        data = unpack_rows(await self.sql.ainvoke({"region": region, "week": week}, config=config))
        if not data["selected"]:
            choices = "; ".join(scope_label(s) for s in sorted(data["scope"], key=lambda s:(s["region"], s["week_start"])))
            return {"messages": [AIMessage(content=f"No snapshot for {region}, {week}. Available scopes: {choices or 'none'}")]}
        scope = data["selected"][0]
        answer = display_review(data, view, state["rich"])
        return {"scope": {"region": scope["region"], "week": scope["week_start"], "view": view},
                "messages": [AIMessage(content=answer)]}

    async def invoke(self, user_query="", **kwargs):
        config = pre_invoke_setup(**kwargs)
        try:
            if self.graph is None:
                self.setup()
            action = action_request(user_query, kwargs)
            # Some Hub sessions omit the A2UI capability header. Learners can
            # explicitly request an interactive dashboard on those sessions.
            wants_dashboard = "interactive dashboard" in str(user_query).casefold()
            result = await self.graph.ainvoke(
                {"messages": [HumanMessage(content=str(user_query))], "action": action or {},
                 "rich": bool(action) or wants_dashboard or rich_client(kwargs)}, config=config)
            return {"messages": [result["messages"][-1]]}
        except Exception:
            ref = uuid4().hex[:10]
            logging.getLogger(__name__).exception("Weekly review %s failed", ref)
            return {"messages": [AIMessage(content=f"The weekly review could not be loaded ({ref}). "
                                 "Check the model settings, Spark compute, and access to the pipeline and renewal tables.")]}

    async def stream(self, user_query="", **kwargs):
        yield await self.invoke(user_query, **kwargs)

    astream = stream


agent = WeeklyBusinessReview()
root_agent = agent


# AIDP's Run Code button can check the assigned Spark compute before deployment.
if __name__ == "__main__":
    import asyncio

    async def check_tables():
        config = pre_invoke_setup()
        agent.setup()
        data = unpack_rows(await agent.sql.ainvoke({"region": "North America", "week": "latest"}, config=config))
        if not data["selected"]:
            raise RuntimeError("No North America snapshot found. Check the North America records in the pipeline and renewal tables.")
        print(display_review(data, "overview", False))

    asyncio.run(check_tables())
