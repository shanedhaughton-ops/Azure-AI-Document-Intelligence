import os, json, argparse, pathlib
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential

def analyze_file(client, path, model):
    with open(path, "rb") as f:
        poller = client.begin_analyze_document(model, document=f)
    return poller.result()

def analyze_url(client, url, model):
    poller = client.begin_analyze_document_from_url(model, url)
    return poller.result()

def main():
    p = argparse.ArgumentParser(description="Analyze documents with Azure AI Document Intelligence")
    p.add_argument("--file", help="Path to local file (PDF/JPG/PNG)")
    p.add_argument("--url", help="Blob/File URL")
    p.add_argument("--model", default="prebuilt-document", help="Model ID (e.g., prebuilt-document, prebuilt-invoice)")
    args = p.parse_args()

    endpoint = os.getenv("AZURE_DOCINTELLIGENCE_ENDPOINT")
    key = os.getenv("AZURE_DOCINTELLIGENCE_KEY")
    if not endpoint or not key:
        raise SystemExit("Set AZURE_DOCINTELLIGENCE_ENDPOINT and AZURE_DOCINTELLIGENCE_KEY env vars.")

    client = DocumentAnalysisClient(endpoint=endpoint, credential=AzureKeyCredential(key))

    if not args.file and not args.url:
        raise SystemExit("Provide --file or --url")

    if args.file:
        result = analyze_file(client, args.file, args.model)
        out_name = pathlib.Path(args.file).stem + f"_{args.model}.json"
    else:
        result = analyze_url(client, args.url, args.model)
        out_name = "url_" + args.model + ".json"

    # Serialize results (simplified)
    data = {
        "model_id": result.model_id,
        "content": result.content,
        "key_value_pairs": [
            {"key": kv.key.content if kv.key else None, "value": kv.value.content if kv.value else None, "confidence": kv.confidence}
            for kv in getattr(result, "key_value_pairs", []) or []
        ],
        "tables": [
            {"row_count": t.row_count, "column_count": t.column_count,
             "cells": [{"rowIndex": c.row_index, "columnIndex": c.column_index, "content": c.content} for c in t.cells]}
            for t in getattr(result, "tables", []) or []
        ]
    }

    os.makedirs("outputs", exist_ok=True)
    out_path = os.path.join("outputs", out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ Saved analysis to {out_path}")

if __name__ == "__main__":
    main()