import spacy
import re
from typing import Dict, List, Set
from collections import Counter
import math

class NLPAnalyzerService:
    """Service for NLP-based resume and job description analysis"""
    
    def __init__(self, model_name: str = 'en_core_web_sm'):
        """Initialize spaCy model"""
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            # If model not found, provide instructions
            raise OSError(
                f"spaCy model '{model_name}' not found. "
                f"Please install it using: python -m spacy download {model_name}"
            )
    
    def analyze_resume_vs_job(self, resume_text: str, job_description: str) -> Dict[str, any]:
        """
        Analyze resume against job description for ATS optimization
        
        Args:
            resume_text: Parsed resume content
            job_description: Target job posting text
            
        Returns:
            Comprehensive analysis results
        """
        # Process documents
        resume_doc = self.nlp(resume_text.lower())
        job_doc = self.nlp(job_description.lower())
        
        # Extract keywords
        resume_keywords = self._extract_keywords(resume_doc)
        job_keywords = self._extract_keywords(job_doc)
        
        # Extract skills
        resume_skills = self._extract_skills(resume_text)
        job_skills = self._extract_skills(job_description)
        
        # Calculate matches and gaps
        keyword_matches = resume_keywords.intersection(job_keywords)
        missing_keywords = job_keywords - resume_keywords
        
        skill_matches = resume_skills.intersection(job_skills)
        missing_skills = job_skills - resume_skills
        
        # Calculate ATS score
        ats_score = self._calculate_ats_score(
            resume_keywords, job_keywords, resume_skills, job_skills, resume_text
        )
        
        # Generate suggestions
        suggestions = self._generate_suggestions(
            ats_score, missing_keywords, missing_skills, resume_text
        )
        
        # Analyze content quality
        rephrasing_recommendations = self._analyze_content_quality(resume_text, resume_doc)
        
        return {
            'ats_score': round(ats_score, 2),
            'keyword_matches': list(keyword_matches),
            'missing_keywords': list(missing_keywords)[:20],  # Top 20
            'skill_matches': list(skill_matches),
            'missing_skills': list(missing_skills),
            'suggestions': suggestions,
            'rephrasing_recommendations': rephrasing_recommendations,
            'statistics': {
                'resume_word_count': len(resume_text.split()),
                'job_word_count': len(job_description.split()),
                'keyword_match_rate': len(keyword_matches) / len(job_keywords) * 100 if job_keywords else 0,
                'skill_match_rate': len(skill_matches) / len(job_skills) * 100 if job_skills else 0
            }
        }
    
    def _extract_keywords(self, doc) -> Set[str]:
        """Extract important keywords using spaCy"""
        keywords = set()
        
        # Extract nouns, proper nouns, and adjectives
        for token in doc:
            if token.pos_ in ['NOUN', 'PROPN', 'ADJ'] and not token.is_stop and len(token.text) > 2:
                keywords.add(token.lemma_)
        
        # Extract named entities
        for ent in doc.ents:
            if ent.label_ in ['ORG', 'PRODUCT', 'SKILL', 'LANGUAGE']:
                keywords.add(ent.text.lower())
        
        # Extract noun chunks
        for chunk in doc.noun_chunks:
            if len(chunk.text.split()) <= 3:  # Only short phrases
                keywords.add(chunk.text.lower())
        
        return keywords
    
    def _extract_skills(self, text: str) -> Set[str]:
        """Extract technical skills and competencies"""
        text_lower = text.lower()
        
        # Common tech skills database (simplified for MVP)
        tech_skills = {
            'python', 'java', 'javascript', 'typescript', 'react', 'angular', 'vue',
            'node.js', 'express', 'flask', 'django', 'spring boot', 'sql', 'nosql',
            'mongodb', 'postgresql', 'mysql', 'redis', 'docker', 'kubernetes',
            'aws', 'azure', 'gcp', 'ci/cd', 'git', 'agile', 'scrum', 'jira',
            'machine learning', 'deep learning', 'nlp', 'computer vision', 'ai',
            'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy',
            'cybersecurity', 'penetration testing', 'security', 'encryption',
            'rest api', 'graphql', 'microservices', 'devops', 'linux', 'bash',
            'html', 'css', 'tailwind', 'bootstrap', 'material ui',
            'testing', 'jest', 'pytest', 'selenium', 'automation'
        }
        
        found_skills = set()
        for skill in tech_skills:
            if skill in text_lower:
                found_skills.add(skill)
        
        return found_skills
    
    def _calculate_ats_score(self, resume_keywords: Set, job_keywords: Set,
                            resume_skills: Set, job_skills: Set, resume_text: str) -> float:
        """
        Calculate ATS compatibility score (0-100)
        
        Factors:
        - Keyword match rate (40%)
        - Skill match rate (30%)
        - Resume length appropriateness (10%)
        - Formatting quality (20%)
        """
        score = 0.0
        
        # Keyword match (40 points)
        if job_keywords:
            keyword_match_rate = len(resume_keywords.intersection(job_keywords)) / len(job_keywords)
            score += keyword_match_rate * 40
        
        # Skill match (30 points)
        if job_skills:
            skill_match_rate = len(resume_skills.intersection(job_skills)) / len(job_skills)
            score += skill_match_rate * 30
        
        # Resume length (10 points)
        word_count = len(resume_text.split())
        if 300 <= word_count <= 800:
            score += 10
        elif 200 <= word_count < 300 or 800 < word_count <= 1000:
            score += 7
        else:
            score += 4
        
        # Formatting quality (20 points) - simplified
        has_sections = any(section in resume_text.lower() for section in 
                          ['experience', 'education', 'skills', 'projects'])
        has_contact = '@' in resume_text
        has_action_verbs = any(verb in resume_text.lower() for verb in 
                              ['developed', 'created', 'managed', 'led', 'implemented'])
        
        if has_sections:
            score += 8
        if has_contact:
            score += 6
        if has_action_verbs:
            score += 6
        
        return min(score, 100)  # Cap at 100
    
    def _generate_suggestions(self, ats_score: float, missing_keywords: Set,
                             missing_skills: Set, resume_text: str) -> List[Dict]:
        """Generate actionable improvement suggestions"""
        suggestions = []
        
        if ats_score < 50:
            suggestions.append({
                'type': 'critical',
                'category': 'overall',
                'message': 'Your resume has low ATS compatibility. Focus on adding relevant keywords and skills.',
                'priority': 1
            })
        
        if missing_keywords:
            top_missing = list(missing_keywords)[:10]
            suggestions.append({
                'type': 'important',
                'category': 'keywords',
                'message': f'Add these important keywords: {", ".join(top_missing)}',
                'keywords': top_missing,
                'priority': 2
            })
        
        if missing_skills:
            suggestions.append({
                'type': 'important',
                'category': 'skills',
                'message': f'Consider adding these skills if you have them: {", ".join(list(missing_skills)[:5])}',
                'skills': list(missing_skills)[:5],
                'priority': 2
            })
        
        word_count = len(resume_text.split())
        if word_count < 300:
            suggestions.append({
                'type': 'warning',
                'category': 'length',
                'message': 'Your resume is too short. Add more details about your experience and projects.',
                'priority': 3
            })
        elif word_count > 1000:
            suggestions.append({
                'type': 'warning',
                'category': 'length',
                'message': 'Your resume is too long. Focus on the most relevant experiences.',
                'priority': 3
            })
        
        return suggestions
    
    def _analyze_content_quality(self, resume_text: str, resume_doc) -> List[Dict]:
        """Analyze content quality and suggest rephrasing"""
        recommendations = []
        
        # Check for passive voice (simplified)
        passive_patterns = re.findall(r'\b(was|were|been|being)\s+\w+ed\b', resume_text.lower())
        if len(passive_patterns) > 5:
            recommendations.append({
                'type': 'style',
                'message': 'Use more active voice. Replace "was developed" with "developed".',
                'examples': passive_patterns[:3]
            })
        
        # Check for weak action verbs
        weak_verbs = ['responsible for', 'worked on', 'helped with', 'assisted in']
        found_weak = [verb for verb in weak_verbs if verb in resume_text.lower()]
        if found_weak:
            recommendations.append({
                'type': 'impact',
                'message': 'Replace weak phrases with strong action verbs.',
                'found': found_weak,
                'suggestions': ['led', 'developed', 'implemented', 'achieved', 'optimized']
            })
        
        # Check for quantifiable achievements
        has_numbers = bool(re.search(r'\d+%|\d+\+|increased|decreased|improved', resume_text.lower()))
        if not has_numbers:
            recommendations.append({
                'type': 'impact',
                'message': 'Add quantifiable achievements (e.g., "Improved performance by 30%").',
            })
        
        return recommendations
