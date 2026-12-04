import json
import operator
import os
import sqlite3
from typing import Annotated, Literal, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.constants import END, START
from langgraph.graph import StateGraph
from langgraph.types import Send
from pydantic import BaseModel, Field

load_dotenv()

GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]


# --- LLM Factory with Temperature Stratification ---
def make_gemini(
    temperature: float = 0.2, model: str = "gemini-3.5-flash-lite"
) -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(
        model=model,
        temperature=temperature,
        google_api_key=GEMINI_API_KEY,
    )


# --- Pydantic Schemas for Strict Structured Outputs ---
class ActorSpec(BaseModel):
    actor_id: str
    role_type: Literal["modeler", "social_scientist", "stakeholder"]
    persona_prompt: str
    working_group: Literal["Climate Change", "Climate Action", "User-Driven"] | None = (
        None
    )


class CapabilityProfile(BaseModel):
    actor_id: str
    discipline_or_sector: str
    what_we_capture: list[str]
    known_blind_spots: list[str]
    needs_from_others: list[str]


class CandidateDilemma(BaseModel):
    actor_id: str
    working_group: Literal["Climate Change", "Climate Action", "User-Driven"]
    theme: str
    lived_or_domain_dilemma: str
    draft_question: str
    minority_or_equity_flag: bool = Field(
        description="True if this captures a marginalized, non-computable, or minority perspective."
    )


class CandidateDilemmaList(BaseModel):
    items: list[CandidateDilemma]


class ResearchQuestion(BaseModel):
    id: str
    working_group: Literal["Climate Change", "Climate Action", "User-Driven"]
    theme: str
    question_text: str
    originating_actors: list[str]
    triage_status: Literal["actionable_in_model", "structural_model_gap"]
    feasibility_rationale: str
    minority_view_preserved: bool


class ResearchQuestionCatalog(BaseModel):
    questions: list[ResearchQuestion]


# --- LangGraph State (TypedDict + Append-Only Reducers) ---
class Phase1State(TypedDict):
    project_charter: str
    actors: list[ActorSpec]
    # Stage 1: Internal Familiarization
    stage1_profiles: Annotated[list[CapabilityProfile], operator.add]
    common_ground_matrix: str
    # Stage 2: Transdisciplinary Alignment & Engagement Charter
    engagement_charter: str
    # Stage 3: Parallel Working Group Elicitation & Triage
    raw_dilemmas: Annotated[list[CandidateDilemma], operator.add]
    triaged_questions: Annotated[list[ResearchQuestion], operator.add]
    final_report_json: str


# --- Default Actor Roster ---
DEFAULT_ACTORS: list[ActorSpec] = [
    ActorSpec(
        actor_id="Modeler_EnergyMacro",
        role_type="modeler",
        persona_prompt="You are an energy-economy-environment modeler representing quantitative optimization and macro-sectoral simulation teams.",
    ),
    ActorSpec(
        actor_id="Modeler_LandClimate",
        role_type="modeler",
        persona_prompt="You are an integrated assessment modeler focused on land use, emissions pathways, climate impacts, and scenario feasibility.",
    ),
    ActorSpec(
        actor_id="SocSci_BehaviorEquity",
        role_type="social_scientist",
        persona_prompt="You are a behavioral and socio-economic researcher studying household choices, distributional fairness, and social acceptance in net-zero transitions.",
    ),
    ActorSpec(
        actor_id="WG1_Citizen_Rural_Livelihood",
        role_type="stakeholder",
        working_group="Climate Change",
        persona_prompt="You are a rural resident and land steward facing climate extremes, local adaptation costs, and administrative complexity.",
    ),
    ActorSpec(
        actor_id="WG1_NGO_BiodiversityLand",
        role_type="stakeholder",
        working_group="Climate Change",
        persona_prompt="You represent a biodiversity and land-use NGO warning against land-grabbing or single-metric carbon forestry that harms ecosystems.",
    ),
    ActorSpec(
        actor_id="WG2_Industry_CircularSME",
        role_type="stakeholder",
        working_group="Climate Action",
        persona_prompt="You run a circular-economy and industrial transition enterprise facing supply-chain bottlenecks, upfront capital costs, and regulatory uncertainty.",
    ),
    ActorSpec(
        actor_id="WG2_Policymaker_Transition",
        role_type="stakeholder",
        working_group="Climate Action",
        persona_prompt="You are a public policy analyst working on Paris-aligned mitigation roadmaps, regional equity, and cross-sectoral trade-offs.",
    ),
    ActorSpec(
        actor_id="WG3_Citizen_LowIncome_Urban",
        role_type="stakeholder",
        working_group="User-Driven",
        persona_prompt="You are a lower-income urban citizen focused on energy and mobility affordability, public transit access, and avoiding bureaucratic burden.",
    ),
    ActorSpec(
        actor_id="WG3_CivilSociety_Sufficiency",
        role_type="stakeholder",
        working_group="User-Driven",
        persona_prompt="You represent a civil society group advocating sufficiency, repair and reuse cultures, and participatory governance alongside technological change.",
    ),
]


# --- Stage 1: Parallel Fan-Out & Synthesis ---
def fan_out_stage1(state: Phase1State) -> list[Send]:
    consortium = [
        a for a in state["actors"] if a.role_type in ("modeler", "social_scientist")
    ]
    return [
        Send(
            "stage1_profile_actor",
            {"project_charter": state["project_charter"], "actor": actor},
        )
        for actor in consortium
    ]


def stage1_profile_actor(payload: dict) -> dict:
    actor: ActorSpec = payload["actor"]
    llm = make_gemini(temperature=0.2).with_structured_output(CapabilityProfile)
    profile = llm.invoke([
        SystemMessage(content=actor.persona_prompt),
        HumanMessage(
            content=(
                f"Project Charter:\n{payload['project_charter']}\n\n"
                f"Produce your CapabilityProfile with actor_id='{actor.actor_id}' "
                "covering what your perspective captures, known blind spots, and what you need from other disciplines."
            )
        ),
    ])
    return {"stage1_profiles": [profile]}


def synthesize_common_ground(state: Phase1State) -> dict:
    llm = make_gemini(temperature=0.1)
    profiles_dump = [p.model_dump() for p in state["stage1_profiles"]]
    resp = llm.invoke([
        SystemMessage(
            content=(
                "You are a transdisciplinary co-design facilitator for Phase 1 (Toward Mutual Understanding). "
                "Synthesize consortium capabilities and blind spots without erasing non-technical caveats."
            )
        ),
        HumanMessage(
            content=f"Synthesize a concise Common Ground Matrix from these consortium profiles:\n{json.dumps(profiles_dump, indent=2)}"
        ),
    ])
    return {"common_ground_matrix": str(resp.content)}


# --- Stage 2: Transdisciplinary Engagement Charter ---
def build_engagement_charter(state: Phase1State) -> dict:
    llm = make_gemini(temperature=0.2)
    resp = llm.invoke([
        SystemMessage(
            content=(
                "You are a transdisciplinary co-design facilitator. Operationalize Phase 1 engagement principles: "
                "(1) build communities of practice, (2) anchor around concrete scenario and model priorities, "
                "(3) ensure inclusive participation, and (4) enforce ZERO-EXCLUSION of non-computable societal questions "
                "by tagging them as structural model gaps rather than dropping them."
            )
        ),
        HumanMessage(
            content=(
                f"Charter:\n{state['project_charter']}\n\n"
                f"Common Ground Matrix:\n{state['common_ground_matrix']}\n\n"
                "Draft a concise Engagement & Co-Framing Charter for Stage 3 multi-stakeholder workshops."
            )
        ),
    ])
    return {"engagement_charter": str(resp.content)}


# --- Stage 3A: Parallel Societal Needs Elicitation (Higher Temperature for Diversity) ---
def fan_out_stage3_societal(state: Phase1State) -> list[Send]:
    stakeholders = [a for a in state["actors"] if a.role_type == "stakeholder"]
    return [
        Send(
            "stage3_elicit_dilemmas",
            {
                "project_charter": state["project_charter"],
                "engagement_charter": state["engagement_charter"],
                "actor": actor,
            },
        )
        for actor in stakeholders
    ]


def stage3_elicit_dilemmas(payload: dict) -> dict:
    actor: ActorSpec = payload["actor"]
    llm = make_gemini(temperature=0.75).with_structured_output(CandidateDilemmaList)
    result = llm.invoke([
        SystemMessage(content=actor.persona_prompt),
        HumanMessage(
            content=(
                f"Project Charter:\n{payload['project_charter']}\n\n"
                f"Engagement Charter:\n{payload['engagement_charter']}\n\n"
                f"Your actor_id is '{actor.actor_id}' and your assigned working_group is '{actor.working_group}'. "
                "Generate 4 concrete dilemmas and draft stakeholder-informed research questions from your lived or sector perspective. "
                "Set minority_or_equity_flag=True when highlighting affordability, administrative friction, local fairness, or non-modeled social realities."
            )
        ),
    ])
    return {"raw_dilemmas": result.items}


# --- Stage 3B: Cross-Epistemic Consolidation & Two-Track Modeler Triage ---
def consolidate_and_triage(state: Phase1State) -> dict:
    llm = make_gemini(temperature=0.1).with_structured_output(ResearchQuestionCatalog)
    dilemmas_dump = [d.model_dump() for d in state["raw_dilemmas"]]
    catalog = llm.invoke([
        SystemMessage(
            content=(
                "You are running Phase 1 synthesis and two-track modeler triage. "
                "Consolidate the stakeholder dilemmas into sharp, stakeholder-informed research questions across "
                "'Climate Change', 'Climate Action', and 'User-Driven' working groups. "
                "STRICT ZERO-EXCLUSION RULE: Do NOT drop questions that current models cannot compute. "
                "Instead, classify each as 'actionable_in_model' or 'structural_model_gap', explain why in "
                "feasibility_rationale, and set minority_view_preserved=True whenever a minority or equity input is retained."
            )
        ),
        HumanMessage(
            content=(
                f"Common Ground Matrix:\n{state['common_ground_matrix']}\n\n"
                f"Engagement Charter:\n{state['engagement_charter']}\n\n"
                f"Stakeholder Dilemmas:\n{json.dumps(dilemmas_dump, indent=2)}"
            )
        ),
    ])
    report = {
        "common_ground_matrix": state["common_ground_matrix"],
        "engagement_charter": state["engagement_charter"],
        "questions": [q.model_dump() for q in catalog.questions],
    }
    return {
        "triaged_questions": catalog.questions,
        "final_report_json": json.dumps(report, indent=2),
    }


# --- Graph Assembly ---
def build_graph(checkpointer):
    builder = StateGraph(Phase1State)

    builder.add_node("stage1_profile_actor", stage1_profile_actor)
    builder.add_node("synthesize_common_ground", synthesize_common_ground)
    builder.add_node("build_engagement_charter", build_engagement_charter)
    builder.add_node("stage3_elicit_dilemmas", stage3_elicit_dilemmas)
    builder.add_node("consolidate_and_triage", consolidate_and_triage)

    builder.add_conditional_edges(START, fan_out_stage1, ["stage1_profile_actor"])
    builder.add_edge("stage1_profile_actor", "synthesize_common_ground")
    builder.add_edge("synthesize_common_ground", "build_engagement_charter")
    builder.add_conditional_edges(
        "build_engagement_charter", fan_out_stage3_societal, ["stage3_elicit_dilemmas"]
    )
    builder.add_edge("stage3_elicit_dilemmas", "consolidate_and_triage")
    builder.add_edge("consolidate_and_triage", END)

    return builder.compile(checkpointer=checkpointer)


if __name__ == "__main__":
    project_charter = (
        "Delivering the next generation of open integrated assessment models for net-zero, "
        "sustainable development. Phase 1 goal: Toward Mutual Understanding—align consortium modelers "
        "and social scientists, establish inclusive engagement boundaries, and co-produce stakeholder-informed "
        "research questions across Climate Change, Climate Action, and User-Driven scenario themes "
        "(covering climate impacts, adaptation, land use and forestry, mitigation and circularity, policy feasibility, "
        "behavior, and sustainable development goals) while separating model-ready questions from structural model gaps."
    )

    conn = sqlite3.connect("phase1_checkpoints.sqlite", check_same_thread=False)
    checkpointer = SqliteSaver(conn)
    graph = build_graph(checkpointer)

    config = {"configurable": {"thread_id": "phase1-run-001"}}
    final_state = graph.invoke(
        {
            "project_charter": project_charter,
            "actors": DEFAULT_ACTORS,
            "stage1_profiles": [],
            "common_ground_matrix": "",
            "engagement_charter": "",
            "raw_dilemmas": [],
            "triaged_questions": [],
            "final_report_json": "",
        },
        config=config,
    )

    with open("phase1_output.json", "w", encoding="utf-8") as f:
        f.write(final_state["final_report_json"])

    print(f"Generated {len(final_state['triaged_questions'])} triaged research questions.")
    for q in final_state["triaged_questions"]:
        print(f"[{q.id}] ({q.working_group} | {q.triage_status}) {q.question_text}")