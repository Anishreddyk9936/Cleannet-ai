from .similarity import check_similarity
from .quality import quality_score

existing_content = [
    "Funny cat video",
    "Daily vlog of my routine",
    "Gaming highlights",
    "Travel vlog in Goa",
    "Motivational speech for students",
    "Cooking chicken biryani recipe"
]

def analyze(text):

    similarity = check_similarity(existing_content, text)
    quality = quality_score(text)

    result = {}

    result["similarity"] = similarity
    result["quality"] = quality

    if similarity > 70:
        result["message"] = "Similar content already exists. Consider improving originality."
    else:
        result["message"] = "Content appears unique."

    return result