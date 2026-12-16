def summarize(scores):
    return {"count": len(scores), "average": round(sum(scores) / len(scores), 2) if scores else None, "maximum": max(scores) if scores else None}
