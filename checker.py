import re


def split_sentences(text):
    text = text.strip()
    if not text:
        return []
    return re.split(r"(?<=[.!?])\s+", text)


def normalize_text(text):
    text = text.lower()
    text = text.strip().rstrip(".!?")
    return " ".join(text.split())


def check_groundedness(reference, answer):
    evidence_by_text = {}
    for sentence in split_sentences(reference):
        key = normalize_text(sentence)
        if key and key not in evidence_by_text:
            evidence_by_text[key] = sentence

    results = []
    for claim in split_sentences(answer):
        key = normalize_text(claim)
        if not key:
            continue

        evidence = evidence_by_text.get(key)
        verdict = "UNSUPPORTED"
        if evidence is not None:
            verdict = "SUPPORTED"

        results.append({
            "claim": claim,
            "verdict": verdict,
            "evidence": evidence,
        })
    return results
