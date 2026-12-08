def run(payload):
    return {"service": "ai-cache-indexer", "ok": True, "items": len(payload)}
