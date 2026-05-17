def normalizar(scores):

    total = sum(scores.values())

    if total == 0:
        return scores

    return {
        k: round((v / total) * 100, 2)
        for k, v in scores.items()
    }