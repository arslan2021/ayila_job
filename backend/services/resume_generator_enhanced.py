"""
AI-Powered Resume Suggestion Generator - Complete Implementation
Creates comprehensive suggested resumes with highlighted recommendations
"""
import json
import os
import re
from typing import Dict, Any, List, Tuple
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.colors import HexColor, black, white, red, blue, green

class ResumeGenerator:
    """AI-powered resume suggestion generator with comprehensive analysis"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom styles for the suggested resume template"""
        # Header style
        self.styles.add(ParagraphStyle(
            name='ResumeHeader',
            parent=self.styles['Title'],
            fontSize=20,
            textColor=HexColor('#2c3e50'),
            alignment=TA_CENTER,
            spaceAfter=12,
            fontName='Helvetica-Bold'
        ))
        
        # Subheader style
        self.styles.add(ParagraphStyle(
            name='ResumeSubHeader',
            parent=self.styles['Heading1'],
            fontSize=14,
            textColor=HexColor('#34495e'),
            alignment=TA_LEFT,
            spaceAfter=6,
            spaceBefore=12,
            fontName='Helvetica-Bold',
            borderWidth=1,
            borderColor=HexColor('#3498db'),
            borderPadding=3
        ))
        
        # Original content style
        self.styles.add(ParagraphStyle(
            name='OriginalContent',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=black,
            alignment=TA_LEFT,
            spaceAfter=6,
            leftIndent=0.2*inch
        ))
        
        # Suggested content style (highlighted)
        self.styles.add(ParagraphStyle(
            name='SuggestedContent',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#1e40af'),
            alignment=TA_LEFT,
            spaceAfter=6,
            leftIndent=0.2*inch,
            backColor=HexColor('#dbeafe')
        ))
        
        # Missing content style (recommendations)
        self.styles.add(ParagraphStyle(
            name='MissingContent',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#dc2626'),
            alignment=TA_LEFT,
            spaceAfter=6,
            leftIndent=0.2*inch,
            backColor=HexColor('#fee2e2')
        ))
        
        # Contact info style
        self.styles.add(ParagraphStyle(
            name='ContactInfo',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=HexColor('#7f8c8d'),
            alignment=TA_CENTER,
            spaceAfter=8
        ))
        
        # Legend style
        self.styles.add(ParagraphStyle(
            name='Legend',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=HexColor('#6b7280'),
            alignment=TA_LEFT,
            spaceAfter=3
        ))

    def generate_optimized_resume(self, 
                                parsed_resume: Dict[str, Any], 
                                job_description: str,
                                analysis_results: Dict[str, Any],
                                user_id: int) -> str:
        """
        Generate a comprehensive suggested resume with highlighted recommendations
        """
        
        # Comprehensive parsing and enhancement
        enhanced_resume = self._comprehensive_resume_analysis(
            parsed_resume, job_description, analysis_results
        )
        
        # Generate PDF with suggestions
        filename = f"suggested_resume_{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join("uploads", "generated", filename)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        self._create_suggested_resume_pdf(enhanced_resume, filepath)
        
        return filepath

    def _comprehensive_resume_analysis(self, 
                                     parsed_resume: Dict[str, Any], 
                                     job_description: str,
                                     analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform comprehensive analysis and enhancement of resume content
        """
        # Extract analysis data
        analysis = analysis_results.get('analysis', {})
        missing_keywords = analysis.get('missing_keywords', [])
        missing_skills = analysis.get('missing_skills', [])
        matched_keywords = analysis.get('keyword_matches', [])
        suggestions = analysis.get('suggestions', [])
        ats_score = analysis.get('ats_score', 0)
        
        # Enhanced resume structure
        enhanced = {
            'original_data': parsed_resume,
            'analysis': analysis,
            'ats_score': ats_score,
            'enhanced_sections': {}
        }
        
        # Extract comprehensive resume data
        enhanced['enhanced_sections']['personal'] = self._extract_personal_info(parsed_resume)
        enhanced['enhanced_sections']['summary'] = self._enhance_professional_summary(
            parsed_resume, job_description, missing_keywords, missing_skills
        )
        enhanced['enhanced_sections']['skills'] = self._enhance_skills_comprehensive(
            parsed_resume, missing_skills, matched_keywords
        )
        enhanced['enhanced_sections']['experience'] = self._enhance_experience_comprehensive(
            parsed_resume, job_description, missing_keywords
        )
        enhanced['enhanced_sections']['education'] = self._extract_education(parsed_resume)
        enhanced['enhanced_sections']['additional'] = self._extract_additional_sections(parsed_resume)
        
        # Generate recommendations
        enhanced['recommendations'] = self._generate_comprehensive_recommendations(
            parsed_resume, job_description, analysis, missing_keywords, missing_skills
        )
        
        return enhanced

    def _extract_personal_info(self, resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract comprehensive personal information"""
        personal = {}
        
        # Extract name
        personal['name'] = self._extract_field(resume, ['name', 'full_name', 'candidate_name'], "Professional Resume")
        
        # Extract contact info
        personal['email'] = self._extract_email(resume)
        personal['phone'] = self._extract_phone(resume)
        personal['location'] = self._extract_field(resume, ['location', 'address', 'city'])
        personal['linkedin'] = self._extract_linkedin(resume)
        personal['github'] = self._extract_github(resume)
        personal['portfolio'] = self._extract_field(resume, ['portfolio', 'website'])
        
        return {k: v for k, v in personal.items() if v}

    def _extract_field(self, resume: Dict[str, Any], field_names: List[str], default: str = "") -> str:
        """Extract field from resume with multiple possible names"""
        for field in field_names:
            if field in resume and resume[field]:
                return str(resume[field]).strip()
        
        # Try to extract from text
        text = self._get_resume_text(resume)
        if text and field_names[0] == 'name':
            return self._extract_name_from_text(text)
        
        return default

    def _get_resume_text(self, resume: Dict[str, Any]) -> str:
        """Get resume text from various possible fields"""
        text_fields = ['text', 'content', 'parsed_text', 'raw_text']
        for field in text_fields:
            if field in resume and resume[field]:
                return str(resume[field])
        return ""

    def _extract_name_from_text(self, text: str) -> str:
        """Extract name from resume text"""
        lines = text.split('\n')[:5]  # Check first 5 lines
        for line in lines:
            line = line.strip()
            # Look for name patterns
            if (len(line.split()) <= 4 and 
                line.replace(' ', '').replace('.', '').isalpha() and
                any(word[0].isupper() for word in line.split())):
                return line
        return "Professional Resume"

    def _extract_email(self, resume: Dict[str, Any]) -> str:
        """Extract email from resume"""
        if 'email' in resume and resume['email']:
            return resume['email']
        
        text = self._get_resume_text(resume)
        if text:
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            matches = re.findall(email_pattern, text)
            if matches:
                return matches[0]
        return ""

    def _extract_phone(self, resume: Dict[str, Any]) -> str:
        """Extract phone number from resume"""
        if 'phone' in resume and resume['phone']:
            return resume['phone']
        
        text = self._get_resume_text(resume)
        if text:
            phone_patterns = [
                r'\b\d{3}-\d{3}-\d{4}\b',
                r'\b\(\d{3}\)\s*\d{3}-\d{4}\b',
                r'\b\d{3}\.\d{3}\.\d{4}\b',
                r'\b\d{10}\b'
            ]
            for pattern in phone_patterns:
                matches = re.findall(pattern, text)
                if matches:
                    return matches[0]
        return ""

    def _extract_linkedin(self, resume: Dict[str, Any]) -> str:
        """Extract LinkedIn URL"""
        if 'linkedin' in resume and resume['linkedin']:
            return resume['linkedin']
        
        text = self._get_resume_text(resume)
        if text:
            linkedin_pattern = r'linkedin\.com/in/[\w-]+'
            matches = re.findall(linkedin_pattern, text)
            if matches:
                return f"https://{matches[0]}"
        return ""

    def _extract_github(self, resume: Dict[str, Any]) -> str:
        """Extract GitHub URL"""
        if 'github' in resume and resume['github']:
            return resume['github']
        
        text = self._get_resume_text(resume)
        if text:
            github_pattern = r'github\.com/[\w-]+'
            matches = re.findall(github_pattern, text)
            if matches:
                return f"https://{matches[0]}"
        return ""

    def _enhance_professional_summary(self, resume: Dict[str, Any], job_desc: str, 
                                     missing_keywords: List[str], missing_skills: List[str]) -> Dict[str, Any]:
        """Enhanced professional summary with suggestions"""
        original_summary = self._extract_summary(resume)
        
        # Generate enhanced version
        enhanced_summary = self._create_enhanced_summary(original_summary, missing_keywords[:5], missing_skills[:3])
        
        return {
            'original': original_summary,
            'enhanced': enhanced_summary,
            'added_keywords': missing_keywords[:5],
            'added_skills': missing_skills[:3],
            'suggestions': [
                "Customize summary for each job application",
                "Include quantifiable achievements",
                "Use keywords from job description naturally"
            ]
        }

    def _extract_summary(self, resume: Dict[str, Any]) -> str:
        """Extract professional summary from resume"""
        summary_fields = ['summary', 'objective', 'profile', 'professional_summary']
        for field in summary_fields:
            if field in resume and resume[field]:
                return str(resume[field])
        
        # Extract from text
        text = self._get_resume_text(resume)
        if text:
            lines = text.split('\n')
            for i, line in enumerate(lines):
                if any(keyword in line.lower() for keyword in ['summary', 'objective', 'profile']):
                    # Get next few lines
                    summary_lines = []
                    for j in range(i+1, min(i+6, len(lines))):
                        if lines[j].strip() and not lines[j].isupper():
                            summary_lines.append(lines[j].strip())
                        else:
                            break
                    return ' '.join(summary_lines)
        
        return "Dedicated professional with proven experience in delivering results"

    def _create_enhanced_summary(self, original: str, keywords: List[str], skills: List[str]) -> str:
        """Create enhanced summary with missing keywords and skills"""
        enhanced = original
        
        # Add skills naturally
        if skills:
            skills_text = ', '.join([str(s) for s in skills])
            enhanced += f" Experienced in {skills_text}."
        
        # Add keywords naturally
        if keywords:
            keywords_text = ', '.join([str(k) for k in keywords[:3]])
            enhanced += f" Skilled in {keywords_text} and related technologies."
        
        return enhanced

    def _enhance_skills_comprehensive(self, resume: Dict[str, Any], missing_skills: List[str], 
                                    matched_keywords: List[str]) -> Dict[str, Any]:
        """Comprehensive skills enhancement"""
        original_skills = self._extract_skills(resume)
        categorized_skills = self._categorize_skills(original_skills)
        suggested_skills = self._suggest_skills(missing_skills)
        
        return {
            'original': original_skills,
            'categorized': categorized_skills,
            'suggested': suggested_skills,
            'matched_keywords': matched_keywords,
            'suggestions': [
                "Add technical skills relevant to the job",
                "Include proficiency levels (Basic, Intermediate, Advanced)",
                "Group skills by category (Programming, Tools, etc.)"
            ]
        }

    def _extract_skills(self, resume: Dict[str, Any]) -> List[str]:
        """Extract skills from resume"""
        skills = []
        
        # Try different skill fields
        skill_fields = ['skills', 'technical_skills', 'core_competencies', 'technologies']
        for field in skill_fields:
            if field in resume and resume[field]:
                if isinstance(resume[field], list):
                    skills.extend([str(s) for s in resume[field]])
                elif isinstance(resume[field], str):
                    skills.extend([s.strip() for s in resume[field].split(',')])
        
        # Extract from text if no structured skills
        if not skills:
            text = self._get_resume_text(resume)
            if text:
                skills = self._extract_skills_from_text(text)
        
        return list(set(skills))  # Remove duplicates

    def _extract_skills_from_text(self, text: str) -> List[str]:
        """Extract skills from text using patterns"""
        skills = []
        
        # Common technical skills
        tech_patterns = [
            r'\b(?:Python|Java|JavaScript|C\+\+|C#|SQL|HTML|CSS|React|Angular|Vue)\b',
            r'\b(?:AWS|Azure|Docker|Kubernetes|Git|Jenkins|Linux|Windows)\b'
        ]
        
        for pattern in tech_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            skills.extend(matches)
        
        # Look for skills sections
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if 'skill' in line.lower():
                for j in range(i+1, min(i+5, len(lines))):
                    skill_line = lines[j].strip()
                    if skill_line:
                        line_skills = re.split(r'[,•|·\-]', skill_line)
                        skills.extend([s.strip() for s in line_skills if s.strip()])
        
        return skills

    def _categorize_skills(self, skills: List[str]) -> Dict[str, List[str]]:
        """Categorize skills"""
        categories = {
            'technical': [],
            'tools': [],
            'soft_skills': [],
            'other': []
        }
        
        technical_keywords = ['python', 'java', 'sql', 'html', 'css', 'react']
        tools_keywords = ['aws', 'docker', 'git', 'excel', 'powerpoint']
        soft_keywords = ['leadership', 'communication', 'teamwork']
        
        for skill in skills:
            skill_lower = skill.lower()
            if any(kw in skill_lower for kw in technical_keywords):
                categories['technical'].append(skill)
            elif any(kw in skill_lower for kw in tools_keywords):
                categories['tools'].append(skill)
            elif any(kw in skill_lower for kw in soft_keywords):
                categories['soft_skills'].append(skill)
            else:
                categories['other'].append(skill)
        
        return categories

    def _suggest_skills(self, missing_skills: List[str]) -> Dict[str, List[str]]:
        """Suggest additional skills"""
        return {
            'high_priority': [str(s) for s in missing_skills[:5]],
            'medium_priority': [str(s) for s in missing_skills[5:10]],
            'nice_to_have': [str(s) for s in missing_skills[10:15]]
        }

    def _enhance_experience_comprehensive(self, resume: Dict[str, Any], job_desc: str, 
                                        missing_keywords: List[str]) -> Dict[str, Any]:
        """Comprehensive experience enhancement"""
        original_experience = self._extract_experience(resume)
        enhanced_experience = []
        
        for exp in original_experience:
            enhanced_exp = self._enhance_single_experience(exp, missing_keywords)
            enhanced_experience.append(enhanced_exp)
        
        return {
            'original': original_experience,
            'enhanced': enhanced_experience,
            'suggestions': [
                "Add quantifiable metrics to achievements",
                "Use action verbs to start bullet points",
                "Include relevant keywords naturally",
                "Focus on results and impact"
            ]
        }

    def _extract_experience(self, resume: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract work experience"""
        if 'experience' in resume and resume['experience']:
            return resume['experience'] if isinstance(resume['experience'], list) else [resume['experience']]
        
        # Extract from text
        text = self._get_resume_text(resume)
        if text:
            return self._extract_experience_from_text(text)
        
        return []

    def _extract_experience_from_text(self, text: str) -> List[Dict[str, Any]]:
        """Extract experience from text"""
        experiences = []
        lines = text.split('\n')
        
        current_exp = {}
        in_experience = False
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if 'experience' in line.lower() or 'employment' in line.lower():
                in_experience = True
                continue
            
            if in_experience and any(section in line.lower() for section in ['education', 'skills']):
                if current_exp:
                    experiences.append(current_exp)
                break
            
            if in_experience:
                if self._looks_like_job_title(line):
                    if current_exp:
                        experiences.append(current_exp)
                    current_exp = {'title': line, 'description': ''}
                elif current_exp:
                    if 'description' in current_exp:
                        current_exp['description'] += '\n' + line
                    else:
                        current_exp['description'] = line
        
        if current_exp:
            experiences.append(current_exp)
        
        return experiences

    def _looks_like_job_title(self, line: str) -> bool:
        """Check if line looks like a job title"""
        words = line.split()
        if 2 <= len(words) <= 6:
            capitalized = sum(1 for word in words if word[0].isupper())
            return capitalized >= len(words) * 0.7
        return False

    def _enhance_single_experience(self, exp: Dict[str, Any], keywords: List[str]) -> Dict[str, Any]:
        """Enhance single experience entry"""
        enhanced = exp.copy()
        
        # Generate suggestions
        enhanced['suggested_bullets'] = []
        enhanced['keyword_suggestions'] = []
        
        # Add keyword suggestions
        original_desc = exp.get('description', '')
        for keyword in keywords[:3]:
            if keyword.lower() not in original_desc.lower():
                enhanced['keyword_suggestions'].append(f"Consider adding: {keyword}")
                enhanced['suggested_bullets'].append(f"• Utilized {keyword} to improve processes and outcomes")
        
        # Add metric suggestions
        if not any(metric in original_desc for metric in ['%', 'increased', 'reduced', 'improved']):
            enhanced['suggested_bullets'].append("• [ADD QUANTIFIABLE METRIC: e.g., 'Increased efficiency by 25%']")
        
        return enhanced

    def _extract_education(self, resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract education information"""
        education = []
        
        if 'education' in resume and resume['education']:
            education = resume['education'] if isinstance(resume['education'], list) else [resume['education']]
        else:
            # Extract from text
            text = self._get_resume_text(resume)
            if text and 'education' in text.lower():
                education = self._extract_education_from_text(text)
        
        return {
            'original': education,
            'suggestions': [
                "Include relevant coursework if recent graduate",
                "Add GPA if 3.5 or higher",
                "Include graduation date if within last 10 years"
            ]
        }

    def _extract_education_from_text(self, text: str) -> List[Dict[str, Any]]:
        """Extract education from text"""
        education = []
        lines = text.split('\n')
        
        in_education = False
        for line in lines:
            line = line.strip()
            if 'education' in line.lower():
                in_education = True
                continue
            
            if in_education and any(section in line.lower() for section in ['experience', 'skills']):
                break
            
            if in_education and line:
                if any(degree in line.lower() for degree in ['bachelor', 'master', 'phd', 'degree']):
                    education.append({'degree': line})
        
        return education

    def _extract_additional_sections(self, resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract additional sections"""
        return {
            'certifications': resume.get('certifications', []),
            'projects': resume.get('projects', []),
            'languages': resume.get('languages', []),
            'awards': resume.get('awards', []),
            'suggestions': [
                "Add relevant certifications",
                "Include notable projects",
                "List additional languages",
                "Mention awards or recognition"
            ]
        }

    def _generate_comprehensive_recommendations(self, resume: Dict[str, Any], job_desc: str,
                                              analysis: Dict[str, Any], missing_keywords: List[str],
                                              missing_skills: List[str]) -> Dict[str, Any]:
        """Generate comprehensive recommendations"""
        return {
            'ats_score': analysis.get('ats_score', 0),
            'missing_keywords': missing_keywords[:10],
            'missing_skills': missing_skills[:8],
            'content_suggestions': [
                "Add quantifiable achievements with specific metrics",
                "Use action verbs to start bullet points",
                "Customize summary for each application",
                "Include relevant keywords naturally in context"
            ],
            'formatting_tips': [
                "Use consistent formatting throughout",
                "Maintain clear section headers",
                "Keep bullet points concise and impactful",
                "Ensure ATS-friendly formatting"
            ]
        }

    def _create_suggested_resume_pdf(self, enhanced_resume: Dict[str, Any], filepath: str):
        """Create comprehensive suggested resume PDF"""
        doc = SimpleDocTemplate(
            filepath,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch
        )
        
        elements = []
        
        # Add legend first
        self._add_legend(elements)
        elements.append(Spacer(1, 12))
        
        # Add all sections
        self._add_header_section(elements, enhanced_resume)
        self._add_contact_section(elements, enhanced_resume)
        self._add_summary_section(elements, enhanced_resume)
        self._add_skills_section(elements, enhanced_resume)
        self._add_experience_section(elements, enhanced_resume)
        self._add_education_section(elements, enhanced_resume)
        self._add_recommendations_section(elements, enhanced_resume)
        
        # Build PDF
        doc.build(elements)

    def _add_legend(self, elements: List):
        """Add color legend"""
        elements.append(Paragraph("RESUME SUGGESTION GUIDE", self.styles['ResumeHeader']))
        elements.append(Paragraph("Black Text: Your Original Content", self.styles['Legend']))
        elements.append(Paragraph("Blue Highlighted: AI Suggested Enhancements", self.styles['SuggestedContent']))
        elements.append(Paragraph("Red Highlighted: Missing Content Recommendations", self.styles['MissingContent']))

    def _add_header_section(self, elements: List, resume: Dict[str, Any]):
        """Add header with name"""
        personal = resume['enhanced_sections']['personal']
        name = personal.get('name', 'Professional Resume')
        elements.append(Paragraph(name, self.styles['ResumeHeader']))
        elements.append(Spacer(1, 6))

    def _add_contact_section(self, elements: List, resume: Dict[str, Any]):
        """Add contact information"""
        personal = resume['enhanced_sections']['personal']
        contact_info = []
        
        for field in ['email', 'phone', 'location', 'linkedin', 'github']:
            if personal.get(field):
                contact_info.append(personal[field])
        
        if contact_info:
            contact_text = " | ".join(contact_info)
            elements.append(Paragraph(contact_text, self.styles['ContactInfo']))
            elements.append(Spacer(1, 12))

    def _add_summary_section(self, elements: List, resume: Dict[str, Any]):
        """Add professional summary with suggestions"""
        summary_data = resume['enhanced_sections']['summary']
        
        elements.append(Paragraph("PROFESSIONAL SUMMARY", self.styles['ResumeSubHeader']))
        elements.append(Paragraph(summary_data['original'], self.styles['OriginalContent']))
        
        if summary_data['enhanced'] != summary_data['original']:
            elements.append(Paragraph("SUGGESTED ENHANCEMENT:", self.styles['SuggestedContent']))
            elements.append(Paragraph(summary_data['enhanced'], self.styles['SuggestedContent']))
        
        elements.append(Spacer(1, 12))

    def _add_skills_section(self, elements: List, resume: Dict[str, Any]):
        """Add skills section with suggestions"""
        skills_data = resume['enhanced_sections']['skills']
        
        elements.append(Paragraph("SKILLS", self.styles['ResumeSubHeader']))
        
        # Original skills
        if skills_data['original']:
            skills_text = " • ".join(skills_data['original'])
            elements.append(Paragraph(f"Current Skills: {skills_text}", self.styles['OriginalContent']))
        
        # Suggested skills
        suggested = skills_data['suggested']
        if suggested['high_priority']:
            high_priority_text = " • ".join(suggested['high_priority'])
            elements.append(Paragraph(f"HIGH PRIORITY TO ADD: {high_priority_text}", self.styles['MissingContent']))
        
        if suggested['medium_priority']:
            medium_priority_text = " • ".join(suggested['medium_priority'])
            elements.append(Paragraph(f"RECOMMENDED TO ADD: {medium_priority_text}", self.styles['SuggestedContent']))
        
        elements.append(Spacer(1, 12))

    def _add_experience_section(self, elements: List, resume: Dict[str, Any]):
        """Add experience section with suggestions"""
        exp_data = resume['enhanced_sections']['experience']
        
        elements.append(Paragraph("PROFESSIONAL EXPERIENCE", self.styles['ResumeSubHeader']))
        
        for exp in exp_data['enhanced']:
            # Job header
            title = exp.get('title', 'Position')
            company = exp.get('company', '')
            if company:
                job_header = f"{title} | {company}"
            else:
                job_header = title
            
            elements.append(Paragraph(job_header, self.styles['OriginalContent']))
            
            # Original description
            if exp.get('description'):
                elements.append(Paragraph(exp['description'], self.styles['OriginalContent']))
            
            # Suggested additions
            if exp.get('suggested_bullets'):
                elements.append(Paragraph("SUGGESTED ADDITIONS:", self.styles['MissingContent']))
                for bullet in exp['suggested_bullets']:
                    elements.append(Paragraph(bullet, self.styles['MissingContent']))
            
            elements.append(Spacer(1, 8))

    def _add_education_section(self, elements: List, resume: Dict[str, Any]):
        """Add education section"""
        edu_data = resume['enhanced_sections']['education']
        
        if edu_data['original']:
            elements.append(Paragraph("EDUCATION", self.styles['ResumeSubHeader']))
            
            for edu in edu_data['original']:
                degree = edu.get('degree', 'Education Entry')
                elements.append(Paragraph(degree, self.styles['OriginalContent']))
            
            elements.append(Spacer(1, 12))

    def _add_recommendations_section(self, elements: List, resume: Dict[str, Any]):
        """Add comprehensive recommendations"""
        recommendations = resume['recommendations']
        
        elements.append(Paragraph("AI OPTIMIZATION RECOMMENDATIONS", self.styles['ResumeSubHeader']))
        
        # ATS Score
        score = recommendations['ats_score']
        elements.append(Paragraph(f"Current ATS Score: {score}%", self.styles['OriginalContent']))
        
        # Content suggestions
        elements.append(Paragraph("CONTENT IMPROVEMENTS:", self.styles['MissingContent']))
        for suggestion in recommendations['content_suggestions']:
            elements.append(Paragraph(f"• {suggestion}", self.styles['MissingContent']))
        
        # Formatting tips
        elements.append(Paragraph("FORMATTING TIPS:", self.styles['SuggestedContent']))
        for tip in recommendations['formatting_tips']:
            elements.append(Paragraph(f"• {tip}", self.styles['SuggestedContent']))