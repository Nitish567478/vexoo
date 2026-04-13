def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def retrieve(query, pyramid):
    best_score = 0
    best_result = None

    for chunk in pyramid:
        scores = [
            similarity(query, chunk.raw_text),
            similarity(query, chunk.summary),
            similarity(query, " ".join(chunk.keywords)),
        ]

        max_score = max(scores)

        if max_score > best_score:
            best_score = max_score
            best_result = chunk

    return best_result