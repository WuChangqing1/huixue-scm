def summarize(scores):
    return {"count": len(scores), "average": round(sum(scores) / len(scores), 2) if scores else 0, "maximum": max(scores) if scores else 0}
