from typing import TypedDict

class State(TypedDict):
    text: str
    entities: str
    summary: dict

from app.services.entity_extractor import extract_entities
from app.services.summarizer import summarize
from app.utils.parser import parse_output

# Node 1
def entity_node(state: State):
    entities = extract_entities(state["text"])
    return {"entities": entities}

# Node 2
def summary_node(state: State):
    combined_input = state["text"] + "\n\nExtracted Info:\n" + state["entities"]
    summary = summarize(combined_input)
    return {"summary": summary}

from langgraph.graph import StateGraph

def build_graph():
    builder = StateGraph(State)

    builder.add_node("entity_extraction", entity_node)
    builder.add_node("summarization", summary_node)
    builder.add_node("formatter", formatter_node)

    builder.set_entry_point("entity_extraction")

    builder.add_edge("entity_extraction", "summarization")
    builder.add_edge("summarization", "formatter")

    return builder.compile()

def formatter_node(state: State):
    parsed = parse_output(state["summary"])
    return {"summary": parsed}