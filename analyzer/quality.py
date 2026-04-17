def quality_score(text):

    words = text.split()

    score = len(words)

    if score < 3:
        return "Low"
    elif score < 6:
        return "Medium"
    else:
        return "High"