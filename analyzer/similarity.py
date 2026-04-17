from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def check_similarity(existing, new_content):

    all_data = existing + [new_content]

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(all_data)

    similarity = cosine_similarity(matrix[-1], matrix[:-1])

    return float(similarity.max()) * 100