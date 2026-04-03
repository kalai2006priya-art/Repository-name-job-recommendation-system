import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv('data/jobs.csv')

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data['skills'])

def recommend_jobs(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    scores = similarity[0]
    top_indexes = scores.argsort()[-3:][::-1]
    return data.iloc[top_indexes]

def skill_gap(user_input, jobs):
    user_skills = set(user_input.lower().split())
    gaps = {}
    for _, row in jobs.iterrows():
        job_skills = set(row['skills'].split())
        gaps[row['job_title']] = list(job_skills - user_skills)
    return gaps
