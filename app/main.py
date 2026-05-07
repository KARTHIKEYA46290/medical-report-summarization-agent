from app.services.summarizer import summarize
from app.services.entity_extractor import extract_entities
from app.agent import build_graph
import json
import pandas as pd
import time

def run_pipeline(text):
    entities = extract_entities(text)
    summary = summarize(text + "\n\nExtracted Info:\n" + entities)

    return {
        "entities": entities,
        "summary": summary
    }


if __name__ == "__main__":
    graph = build_graph()

    df = pd.read_csv("data/medical_data.csv")

    # clean
    df = df.dropna(subset=["transcription"])

    # take small sample first
    samples = df["transcription"].head(5)

    results = []

    for i, text in enumerate(samples):
        start = time.time()

        result = graph.invoke({
            "text": text,
            "entities": "",
            "summary": {}
        })

        end = time.time()

        latency = end - start

        print(f"\n===== REPORT {i+1} =====\n")
        print(json.dumps(result["summary"], indent=2))
        print(f"\nLatency: {latency:.2f} seconds\n")
        results.append({
            "input": text,
            "output": result["summary"],
            "latency": latency
        })

    # save results
    pd.DataFrame(results).to_csv("output/results.csv", index=False)
