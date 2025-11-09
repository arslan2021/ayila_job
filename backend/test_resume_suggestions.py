from services.resume_generator import ResumeGenerator


def main():
    rg = ResumeGenerator()

    # Example parsed resume (partial)
    parsed_resume = {
        "name": "Jane Developer",
        "email": "jane@example.com",
        "skills": ["python", "flask"],
        "experience": [
            {"title": "Software Engineer", "company": "Acme", "description": "Developed web services"}
        ],
        "summary": "Passionate developer"
    }

    # Example analysis results simulating NLP/ATS output
    analysis_results = {
        "analysis": {
            "ats_score": 62,
            "missing_keywords": ["AWS", "Docker", "Kubernetes"],
            "missing_skills": ["docker", "kubernetes"],
            "skills": {"matched": ["python"], "missing": ["docker", "kubernetes"]}
        }
    }

    enhanced = rg._extract_and_enhance_all_data(parsed_resume, "", analysis_results)

    print("--- Suggestions ---")
    for s in enhanced.get('suggestions', []):
        print(s)

    print("--- AI Recommendations ---")
    print(enhanced.get('ai_recommendations'))


if __name__ == '__main__':
    main()
