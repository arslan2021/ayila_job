"""
Enhanced AI-Powered Resume Suggestion Generator
Creates comprehensive suggested resumes with highlighted recommendations and full data usage
"""
import json
import os
import re
from typing import Dict, Any, List, Tuple
from datetime import datetime
# Note: reportlab imports are performed lazily inside methods that create PDFs
# so the module can be imported in environments without reportlab installed
# (useful for testing the suggestion logic without PDF dependencies).

# Provide lightweight fallback stubs for ReportLab flowables so static analysis
# and imports at module level don't fail when ReportLab isn't available.
try:
    # Try importing common platypus names for better editor support when reportlab is installed
    from reportlab.platypus import Paragraph, Spacer, SimpleDocTemplate, Table, TableStyle, PageBreak  # type: ignore
    from reportlab.lib.pagesizes import letter  # type: ignore
    from reportlab.lib.units import inch  # type: ignore
except Exception:
    # Minimal no-op placeholders used only when ReportLab is not installed; real objects
    # are set at PDF-creation time inside _create_pdf_resume via lazy imports.
    class _DummyFlowable:
        def __init__(self, *args, **kwargs):
            pass

        def wrap(self, *args, **kwargs):
            return (0, 0)

        def drawOn(self, *args, **kwargs):
            return None

    Paragraph = _DummyFlowable  # type: ignore
    Spacer = _DummyFlowable  # type: ignore
    SimpleDocTemplate = None
    Table = _DummyFlowable  # type: ignore
    TableStyle = object
    PageBreak = _DummyFlowable  # type: ignore
    letter = None
    inch = 72

class ResumeGenerator:
    """Enhanced AI-powered resume suggestion generator with comprehensive analysis"""
    
    def __init__(self):
        # Defer ReportLab stylesheet creation until PDF generation so the
        # module can be imported and the suggestion logic can be tested
        # without reportlab installed.
        self.styles = None
    
    def _setup_custom_styles(self):
        """Setup custom styles for the suggested resume template"""
        # Lazily import ReportLab components so the module can be imported
        # on systems without reportlab. If reportlab is not available we create
        # a minimal dummy styles object so code that inspects suggestions can
        # run without PDF support.
        if self.styles is not None:
            try:
                if 'ResumeHeader' in self.styles:
                    return
            except Exception:
                pass

        try:
            # Use dynamic imports to avoid static-analysis import errors in editors
            import importlib
            styles_mod = importlib.import_module('reportlab.lib.styles')
            getSampleStyleSheet = getattr(styles_mod, 'getSampleStyleSheet')
            ParagraphStyle = getattr(styles_mod, 'ParagraphStyle')

            enums = importlib.import_module('reportlab.lib.enums')
            TA_LEFT = getattr(enums, 'TA_LEFT')
            TA_CENTER = getattr(enums, 'TA_CENTER')
            TA_JUSTIFY = getattr(enums, 'TA_JUSTIFY')

            units_mod = importlib.import_module('reportlab.lib.units')
            inch = getattr(units_mod, 'inch')

            colors_mod = importlib.import_module('reportlab.lib.colors')
            HexColor = getattr(colors_mod, 'HexColor')
            black = getattr(colors_mod, 'black')
            white = getattr(colors_mod, 'white')
            red = getattr(colors_mod, 'red')
            blue = getattr(colors_mod, 'blue')
            green = getattr(colors_mod, 'green')
            orange = getattr(colors_mod, 'orange')
        except Exception as e:
            # reportlab not available; create dummy styles container
            print("⚠️ reportlab not available; PDF generation disabled:", e)

            class DummyStyle:
                def __init__(self, name=''):
                    self.name = name

            class DummyStyles(dict):
                def add(self, style):
                    self[style.name] = style
                def __getitem__(self, k):
                    return DummyStyle(k)
                def __contains__(self, k):
                    return False

            self.styles = DummyStyles()
            return

        # Real ReportLab is available; create actual stylesheet
        self.styles = getSampleStyleSheet()

        # Header style
        self.styles.add(ParagraphStyle(
            name='ResumeHeader',
            parent=self.styles['Title'],
            fontSize=22,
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
            alignment=TA_JUSTIFY,
            spaceAfter=6,
            leftIndent=0.2*inch
        ))

        # Suggested content style (highlighted)
        self.styles.add(ParagraphStyle(
            name='SuggestedContent',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#1565C0'),
            alignment=TA_JUSTIFY,
            spaceAfter=6,
            leftIndent=0.2*inch,
            backColor=HexColor('#E3F2FD')
        ))

        # Missing content style (red highlight)
        self.styles.add(ParagraphStyle(
            name='MissingContent',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#D32F2F'),
            alignment=TA_JUSTIFY,
            spaceAfter=6,
            leftIndent=0.2*inch,
            backColor=HexColor('#FFEBEE')
        ))

        # Bullet point style
        self.styles.add(ParagraphStyle(
            name='BulletPoint',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=black,
            alignment=TA_LEFT,
            spaceAfter=3,
            leftIndent=0.4*inch,
            bulletIndent=0.2*inch
        ))

        # Suggested bullet point style
        self.styles.add(ParagraphStyle(
            name='SuggestedBullet',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=HexColor('#1565C0'),
            alignment=TA_LEFT,
            spaceAfter=3,
            leftIndent=0.4*inch,
            bulletIndent=0.2*inch,
            backColor=HexColor('#E3F2FD')
        ))

        # Legend style
        self.styles.add(ParagraphStyle(
            name='Legend',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=HexColor('#666666'),
            alignment=TA_LEFT,
            spaceAfter=3
        ))

        # Resume body style
        self.styles.add(ParagraphStyle(
            name='ResumeBody',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=black,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
            leftIndent=0.1*inch
        ))

        # Contact info style
        self.styles.add(ParagraphStyle(
            name='ContactInfo',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=HexColor('#555555'),
            alignment=TA_CENTER,
            spaceAfter=8
        ))

    def generate_optimized_resume(self, 
                                parsed_resume: Dict[str, Any], 
                                job_description: str,
                                analysis_results: Dict[str, Any],
                                user_id: int) -> str:
        """
        Generate a comprehensive suggested resume with all parsed data and ATS-based enhancements
        
        Args:
            parsed_resume: Complete parsed resume data
            job_description: Target job description
            analysis_results: Complete NLP analysis results
            user_id: User ID for file naming
            
        Returns:
            str: Path to generated suggested resume PDF
        """
        
        print(f"🔍 Generating comprehensive suggested resume for user {user_id}")
        print(f"📋 Parsed resume keys: {list(parsed_resume.keys()) if parsed_resume else 'None'}")
        print(f"📊 Analysis results keys: {list(analysis_results.keys()) if analysis_results else 'None'}")
        
        try:
            # Comprehensive data extraction and enhancement
            print("🔄 Starting data extraction and enhancement...")
            enhanced_resume = self._extract_and_enhance_all_data(
                parsed_resume, job_description, analysis_results
            )
            print("✅ Data extraction completed successfully")
            
            # Generate suggested resume PDF
            filename = f"suggested_resume_{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filepath = os.path.join("uploads", "generated", filename)
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            print("🔄 Starting PDF creation...")
            self._create_pdf_resume(enhanced_resume, filepath)
            print("✅ PDF creation completed successfully")
            
        except Exception as e:
            print(f"❌ Error during resume generation: {str(e)}")
            print(f"📍 Error type: {type(e).__name__}")
            import traceback
            traceback.print_exc()
            raise e
        
        print(f"✅ Comprehensive suggested resume generated: {filepath}")
        return filepath

    def _extract_and_enhance_all_data(self, 
                                    parsed_resume: Dict[str, Any], 
                                    job_description: str,
                                    analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract ALL available data from parsed resume and enhance with ATS analysis
        """
        print("🔍 Extracting and enhancing all resume data...")
        
        # Handle case where parsed_resume might be a string
        if isinstance(parsed_resume, str):
            try:
                parsed_resume = json.loads(parsed_resume)
            except:
                parsed_resume = {'raw_text': parsed_resume}
        
        if not parsed_resume:
            parsed_resume = {}
        
        # Start with comprehensive data extraction
        enhanced = {
            'original_data': parsed_resume.copy(),
            'job_description': job_description,
            'analysis': analysis_results,
        }
        
        # Extract personal information with fallbacks
        enhanced['personal_info'] = self._extract_personal_info(parsed_resume)
        
        # Extract and enhance summary/objective
        enhanced['summary'] = self._extract_and_enhance_summary(parsed_resume, analysis_results)
        
        # Extract and enhance skills comprehensively
        enhanced['skills'] = self._extract_and_enhance_skills(parsed_resume, analysis_results)
        
        # Extract and enhance work experience
        enhanced['experience'] = self._extract_and_enhance_experience(parsed_resume, analysis_results, job_description)
        
        # Extract education information
        enhanced['education'] = self._extract_education(parsed_resume)
        
        # Extract additional sections
        enhanced['additional_sections'] = self._extract_additional_sections(parsed_resume)
        
        # Generate comprehensive suggestions
        enhanced['suggestions'] = self._generate_comprehensive_suggestions(enhanced, analysis_results)

        # Provide structured AI recommendations used by PDF renderer
        # Map analysis_results into the shape expected by _add_recommendations_section
        analysis = analysis_results.get('analysis', analysis_results)
        enhanced['ai_recommendations'] = {
            'missing_keywords': analysis.get('missing_keywords', []),
            'recommended_skills': analysis.get('missing_skills', []) or analysis.get('missing_skills', []),
            'optimization_tips': enhanced.get('suggestions', [])
        }

        # Generate concrete, ready-to-insert resume bullets and suggested lines
        enhanced['concrete_suggestions'] = self._generate_concrete_suggestions(enhanced, analysis_results)
        
        print(f"✅ Data extraction complete. Sections found: {list(enhanced.keys())}")
        return enhanced

    def _extract_personal_info(self, parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract all personal information from resume"""
        personal = {}
        
        # Try multiple fields for name
        personal['name'] = (
            parsed_resume.get('name') or 
            parsed_resume.get('full_name') or 
            parsed_resume.get('candidate_name') or
            'Professional Candidate'
        )
        
        # Contact information
        personal['email'] = parsed_resume.get('email', '')
        personal['phone'] = parsed_resume.get('phone', parsed_resume.get('phone_number', ''))
        personal['location'] = (
            parsed_resume.get('location') or 
            parsed_resume.get('address') or 
            parsed_resume.get('city', '')
        )
        
        # Professional links
        personal['linkedin'] = parsed_resume.get('linkedin', parsed_resume.get('linkedin_url', ''))
        personal['website'] = parsed_resume.get('website', parsed_resume.get('portfolio', ''))
        personal['github'] = parsed_resume.get('github', '')
        
        print(f"📋 Extracted personal info: {personal}")
        return personal

    def _extract_and_enhance_summary(self, parsed_resume: Dict[str, Any], analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Extract and enhance professional summary"""
        analysis = analysis_results.get('analysis', analysis_results)
        
        original_summary = (
            parsed_resume.get('summary') or 
            parsed_resume.get('objective') or 
            parsed_resume.get('professional_summary') or
            parsed_resume.get('career_objective') or
            ''
        )
        
        # Get missing elements for enhancement
        missing_keywords = analysis.get('missing_keywords', [])
        missing_skills = analysis.get('missing_skills', [])
        
        # Create enhanced summary
        enhanced_summary = original_summary
        suggestions = []
        
        if missing_keywords[:3]:  # Top 3 missing keywords
            keyword_suggestion = f"Consider incorporating these key terms: {', '.join(str(k) for k in missing_keywords[:3])}"
            suggestions.append(keyword_suggestion)
            
        if missing_skills[:2]:  # Top 2 missing skills
            skill_suggestion = f"Highlight experience with: {', '.join(str(s) for s in missing_skills[:2])}"
            suggestions.append(skill_suggestion)
        
        # Length and impact suggestions
        if len(original_summary) < 100:
            suggestions.append("Expand summary to 100-150 words for better impact")
        elif len(original_summary) > 200:
            suggestions.append("Consider condensing summary to 150-200 words for better readability")
            
        return {
            'original': original_summary,
            'enhanced': enhanced_summary,
            'suggestions': suggestions,
            'missing_keywords': missing_keywords[:5],
            'missing_skills': missing_skills[:3]
        }

    def _extract_and_enhance_skills(self, parsed_resume: Dict[str, Any], analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Extract and categorize all skills with ATS enhancements"""
        analysis = analysis_results.get('analysis', analysis_results)
        
        # Extract existing skills from multiple possible fields
        existing_skills = []
        skill_fields = ['skills', 'technical_skills', 'core_competencies', 'technologies', 'tools']
        
        for field in skill_fields:
            if field in parsed_resume:
                field_skills = parsed_resume[field]
                if isinstance(field_skills, list):
                    existing_skills.extend(field_skills)
                elif isinstance(field_skills, str):
                    # Parse comma-separated or line-separated skills
                    existing_skills.extend([s.strip() for s in re.split(r'[,\n•\-]', field_skills) if s.strip()])
        
        # Remove duplicates while preserving order
        seen = set()
        unique_skills = []
        for skill in existing_skills:
            skill_clean = str(skill).strip().lower()
            if skill_clean and skill_clean not in seen:
                seen.add(skill_clean)
                unique_skills.append(str(skill).strip())
        
        # Get ATS analysis
        matched_skills = analysis.get('skills', {}).get('matched', [])
        missing_skills = analysis.get('skills', {}).get('missing', [])
        
        # If no structured analysis, use fallback
        if not matched_skills and not missing_skills:
            matched_skills = analysis.get('keyword_matches', [])
            missing_skills = analysis.get('missing_keywords', [])
        
        print(f"🔧 Skills extraction: Found {len(unique_skills)} existing, {len(missing_skills)} missing")
        
        return {
            'original_skills': unique_skills,
            'matched_skills': [str(s) for s in matched_skills],
            'missing_skills': [str(s) for s in missing_skills[:10]],  # Top 10 missing
            'suggestions': [
                f"Add these job-relevant skills: {', '.join(str(s) for s in missing_skills[:5])}",
                "Consider grouping skills by category (Technical, Tools, Soft Skills)",
                "Use specific technologies mentioned in job description"
            ]
        }

    def _extract_and_enhance_experience(self, parsed_resume: Dict[str, Any], analysis_results: Dict[str, Any], job_description: str) -> Dict[str, Any]:
        """Extract and enhance work experience with ATS optimization"""
        analysis = analysis_results.get('analysis', analysis_results)
        
        # Extract experience from multiple possible fields
        experience_data = (
            parsed_resume.get('experience') or 
            parsed_resume.get('work_experience') or 
            parsed_resume.get('employment_history') or 
            parsed_resume.get('professional_experience') or
            []
        )
        
        if not isinstance(experience_data, list):
            experience_data = []
        
        enhanced_experience = []
        missing_keywords = analysis.get('missing_keywords', [])
        
        for i, exp in enumerate(experience_data):
            if not isinstance(exp, dict):
                continue
                
            enhanced_exp = {
                'original': exp,
                'title': exp.get('title', exp.get('position', exp.get('job_title', ''))),
                'company': exp.get('company', exp.get('organization', exp.get('employer', ''))),
                'dates': exp.get('dates', exp.get('duration', exp.get('period', ''))),
                'location': exp.get('location', ''),
                'description': exp.get('description', exp.get('responsibilities', exp.get('duties', ''))),
                'achievements': exp.get('achievements', []),
                'suggestions': []
            }
            
            # Analyze and suggest improvements
            description = enhanced_exp['description']
            if description:
                # Check for quantifiable achievements
                if not re.search(r'\d+%|\$\d+|\d+\+', description):
                    enhanced_exp['suggestions'].append("Add quantifiable achievements (percentages, dollar amounts, numbers)")
                
                # Check for action verbs
                action_verbs = ['led', 'managed', 'developed', 'implemented', 'created', 'improved', 'increased', 'reduced']
                if not any(verb in description.lower() for verb in action_verbs):
                    enhanced_exp['suggestions'].append("Start bullet points with strong action verbs")
                
                # Suggest missing keywords for this role
                relevant_keywords = [kw for kw in missing_keywords[:3] if str(kw).lower() not in description.lower()]
                if relevant_keywords:
                    enhanced_exp['suggestions'].append(f"Consider incorporating: {', '.join(str(k) for k in relevant_keywords)}")
            
            enhanced_experience.append(enhanced_exp)
        
        print(f"💼 Experience extraction: Found {len(enhanced_experience)} positions")
        
        return {
            'positions': enhanced_experience,
            'total_experience': len(experience_data),
            'suggestions': [
                "Use reverse chronological order (most recent first)",
                "Include 3-5 bullet points per position",
                "Focus on achievements, not just responsibilities",
                "Quantify impact wherever possible"
            ]
        }

    def _extract_education(self, parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract education information"""
        education_data = (
            parsed_resume.get('education') or 
            parsed_resume.get('educational_background') or
            []
        )
        
        if not isinstance(education_data, list):
            education_data = []
        
        formatted_education = []
        for edu in education_data:
            if isinstance(edu, dict):
                formatted_education.append({
                    'degree': edu.get('degree', edu.get('qualification', '')),
                    'field': edu.get('field', edu.get('major', edu.get('subject', ''))),
                    'school': edu.get('school', edu.get('institution', edu.get('university', ''))),
                    'year': edu.get('year', edu.get('graduation_year', edu.get('date', ''))),
                    'gpa': edu.get('gpa', ''),
                    'honors': edu.get('honors', edu.get('awards', []))
                })
        
        return {
            'degrees': formatted_education,
            'suggestions': [
                "List education in reverse chronological order",
                "Include GPA if 3.5 or higher",
                "Add relevant coursework if recent graduate"
            ]
        }

    def _extract_additional_sections(self, parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract additional resume sections"""
        additional = {}
        
        # Certifications
        additional['certifications'] = (
            parsed_resume.get('certifications') or 
            parsed_resume.get('certificates') or
            []
        )
        
        # Languages
        additional['languages'] = parsed_resume.get('languages', [])
        
        # Projects
        additional['projects'] = parsed_resume.get('projects', [])
        
        # Awards
        additional['awards'] = (
            parsed_resume.get('awards') or 
            parsed_resume.get('honors') or
            []
        )
        
        # Publications
        additional['publications'] = parsed_resume.get('publications', [])
        
        # Volunteer work
        additional['volunteer'] = (
            parsed_resume.get('volunteer') or 
            parsed_resume.get('volunteer_work') or
            []
        )
        
        return additional

    def _generate_comprehensive_suggestions(self, enhanced_resume: Dict[str, Any], analysis_results: Dict[str, Any]) -> List[str]:
        """Generate comprehensive improvement suggestions"""
        suggestions = []
        analysis = analysis_results.get('analysis', analysis_results)
        
        # ATS Score based suggestions — do NOT expose the numeric ATS score in suggestions
        ats_score = analysis.get('ats_score', None)
        if ats_score is None:
            # No score available; provide general advice
            suggestions.append("🎯 PRIORITY: Focus on adding missing keywords and skills to improve ATS matching.")
        else:
            # Provide qualitative guidance without revealing the numeric score
            if ats_score < 70:
                suggestions.append("🎯 PRIORITY: Focus on adding missing keywords and skills to improve ATS matching.")
            elif ats_score < 85:
                suggestions.append("📈 GOOD: Small, targeted improvements (keywords, skills, quantifiable achievements) will help.")
            else:
                suggestions.append("🌟 EXCELLENT: Content aligns well with the job—minor tweaks may further optimize readability.")
        
        # Keyword suggestions
        missing_keywords = analysis.get('missing_keywords', [])
        if missing_keywords:
            suggestions.append(f"🔑 Add these important keywords: {', '.join(str(k) for k in missing_keywords[:5])}")
        
        # Skill suggestions
        missing_skills = analysis.get('missing_skills', [])
        if missing_skills:
            suggestions.append(f"💡 Consider highlighting these skills: {', '.join(str(s) for s in missing_skills[:3])}")
        
        # Format suggestions
        suggestions.extend([
            "📝 Use bullet points for easy scanning",
            "📏 Keep resume to 1-2 pages maximum",
            "🎨 Use consistent formatting and fonts",
            "📞 Include updated contact information",
            "🔗 Add LinkedIn profile URL",
            "📊 Quantify achievements with numbers/percentages",
            "⚡ Use action verbs to start bullet points",
            "🎯 Tailor content to match job requirements"
        ])
        
        return suggestions

    def _generate_concrete_suggestions(self, enhanced_resume: Dict[str, Any], analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate concrete, ready-to-insert resume bullets based on missing skills/keywords.

        This returns a dict with keys:
        - bullets: a list of suggested resume bullet strings
        - summary_suggestions: suggested summary lines (if any)
        """
        analysis = analysis_results.get('analysis', analysis_results)
        missing_keywords = analysis.get('missing_keywords', []) or []
        missing_skills = analysis.get('missing_skills', []) or []

        # Enhanced templates for common skills/roles with contextual phrasing
        templates = {
            'docker': "Implemented and maintained Docker container workflows to standardize deployments and reduce environment-related issues.",
            'kubernetes': "Orchestrated production deployments with Kubernetes to improve scalability and availability of services.",
            'aws': "Managed AWS infrastructure (EC2, S3, Lambda) to build scalable and cost-effective solutions.",
            'python': "Developed backend systems and automation in Python, improving reliability and performance.",
            'flask': "Built RESTful APIs using Flask with authentication, validation, and test coverage.",
            'react': "Implemented responsive UIs with React, optimizing performance and accessibility.",
            'sql': "Designed and optimized SQL queries and database schemas to improve data throughput and reduce latency.",
            'terraform': "Automated infrastructure provisioning using Terraform to enable reproducible environments.",
            'nlp': "Applied NLP techniques to extract insights from unstructured text and improve classification accuracy.",
            'digital forensics': "Conducted digital forensics investigations, collecting evidence, analyzing artifacts, and producing investigative reports.",
            'security': "Performed security assessments and implemented controls to mitigate identified vulnerabilities.",
            'cybersecurity': "Implemented cybersecurity measures including monitoring, incident response, and vulnerability management.",
            'incident response': "Led incident response efforts to identify, contain, and remediate security incidents, reducing mean time to resolution.",
            'splunk': "Utilized Splunk for security monitoring and log analysis to detect and investigate incidents.",
            'siem': "Managed SIEM solutions to centralize logs, detect anomalies, and generate actionable alerts.",
            'docker-compose': "Used docker-compose to manage multi-container development and testing environments.",
        }

        # Words to ignore because they're generic or fragmentary
        ignore_tokens = {'senior', 'role', 'position', 'job', 'jobs', 'apply', 'applying', 'job-relevant', 'jobtitle'}

        bullets = []

        def clean_token(t):
            if not t:
                return ''
            return str(t).strip().lower()

        # Prefer missing_skills for concrete suggestion prompts
        for s in missing_skills:
            key = clean_token(s)
            if not key or key in ignore_tokens:
                continue

            # If there's a rich template available, convert it into a suggestion prompt
            if key in templates:
                # Turn the template into a suggestion prompt (short guidance)
                bullets.append(f"Add a bullet describing work with {key.title()}: {templates[key].split('.')[0]}. Include tools used and measurable outcome (e.g., reduced X by Y%).")
                continue

            # If the token looks like a multi-word role or role-like, create a role suggestion
            if ' ' in key or any(sub in key for sub in ('analyst', 'engineer', 'specialist', 'consultant', 'manager')):
                role = key.title()
                bullets.append(f"Add a bullet describing a {role} role: list responsibilities, tools used, and the measurable impact (e.g., incidents handled, MTTR improvements).")
                continue

            # Otherwise create a concise skill-focused suggestion prompt
            bullets.append(f"Add a bullet that demonstrates experience with {key.title()}; include project context, tools, and a measurable result.")

        # Now add keyword-based suggestions if not covered
        for k in missing_keywords:
            key = clean_token(k)
            if not key or key in ignore_tokens:
                continue

            if key in templates and templates[key] not in bullets:
                bullets.append(f"Add a bullet describing experience with {key.title()}: {templates[key].split('.')[0]}. Mention tools and outcomes.")
                continue

            # If keyword contains role-like words, create role-oriented suggestion
            if ' ' in key or any(sub in key for sub in ('analyst', 'engineer', 'specialist', 'manager')):
                role = key.title()
                bullets.append(f"Illustrate experience as a {role} by describing a relevant project, your responsibilities, and the measurable impact.")
            else:
                bullets.append(f"Highlight experience with {key.title()} by describing a specific project, tools used, and quantifiable results.")

        # Deduplicate while preserving order
        seen = set()
        final_bullets = []
        for b in bullets:
            if b not in seen:
                seen.add(b)
                final_bullets.append(b)

        # Limit output
        return {'bullets': final_bullets[:12], 'summary_suggestions': []}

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
        
        # 1. Extract and enhance personal information
        enhanced['enhanced_sections']['personal'] = self._enhance_personal_info(parsed_resume)
        
        # 2. Extract and enhance professional summary
        enhanced['enhanced_sections']['summary'] = self._enhance_professional_summary(
            parsed_resume, job_description, missing_keywords, missing_skills
        )
        
        # 3. Extract and enhance skills
        enhanced['enhanced_sections']['skills'] = self._enhance_skills_comprehensive(
            parsed_resume, missing_skills, matched_keywords
        )
        
        # 4. Extract and enhance work experience
        enhanced['enhanced_sections']['experience'] = self._enhance_experience_comprehensive(
            parsed_resume, job_description, missing_keywords
        )
        
        # 5. Extract and enhance education
        enhanced['enhanced_sections']['education'] = self._enhance_education_section(parsed_resume)
        
        # 6. Extract additional sections (certifications, projects, etc.)
        enhanced['enhanced_sections']['additional'] = self._extract_additional_sections(parsed_resume)
        
        # 7. Generate comprehensive recommendations
        enhanced['recommendations'] = self._generate_comprehensive_recommendations(
            parsed_resume, job_description, analysis, missing_keywords, missing_skills
        )
        
        return enhanced

    def _enhance_personal_info(self, resume: Dict[str, Any]) -> Dict[str, Any]:
        """Extract and organize personal information"""
        personal = {
            'name': self._extract_name(resume),
            'email': self._extract_email(resume),
            'phone': self._extract_phone(resume),
            'location': self._extract_location(resume),
            'linkedin': self._extract_linkedin(resume),
            'portfolio': self._extract_portfolio(resume),
            'github': self._extract_github(resume)
        }
        return {k: v for k, v in personal.items() if v}  # Remove empty values

    def _extract_name(self, resume: Dict[str, Any]) -> str:
        """Extract name from various possible fields"""
        name_fields = ['name', 'full_name', 'candidate_name', 'applicant_name']
        for field in name_fields:
            if field in resume and resume[field]:
                return str(resume[field]).strip()
        
        # Try to extract from text if structured data not available
        text = resume.get('text', '') or resume.get('content', '') or resume.get('parsed_text', '')
        if text:
            # Ensure text is a string before calling split
            if not isinstance(text, str):
                text = str(text)
            
            lines = text.split('\n')[:5]  # Check first 5 lines
            for line in lines:
                line = line.strip()
                # Look for name patterns (capitalized words, not too long)
                if len(line.split()) <= 4 and line.replace(' ', '').replace('.', '').isalpha():
                    if any(word[0].isupper() for word in line.split()):
                        return line
        
        return "Professional Resume"

    def _extract_email(self, resume: Dict[str, Any]) -> str:
        """Extract email from resume"""
        if 'email' in resume and resume['email']:
            return resume['email']
        
        # Extract from text using regex
        text = resume.get('text', '') or resume.get('content', '') or resume.get('parsed_text', '')
        if text:
            # Ensure text is a string before regex operations
            if not isinstance(text, str):
                text = str(text)
            
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            matches = re.findall(email_pattern, text)
            if matches:
                return matches[0]
        
        return ""

    def _extract_phone(self, resume: Dict[str, Any]) -> str:
        """Extract phone number from resume"""
        if 'phone' in resume and resume['phone']:
            return resume['phone']
        
        text = resume.get('text', '') or resume.get('content', '') or resume.get('parsed_text', '')
        if text:
            # Ensure text is a string before regex operations
            if not isinstance(text, str):
                text = str(text)
            
            # Phone number patterns
            phone_patterns = [
                r'\b\d{3}-\d{3}-\d{4}\b',  # 123-456-7890
                r'\b\(\d{3}\)\s*\d{3}-\d{4}\b',  # (123) 456-7890
                r'\b\d{3}\.\d{3}\.\d{4}\b',  # 123.456.7890
                r'\b\d{10}\b',  # 1234567890
                r'\+1\s*\d{3}\s*\d{3}\s*\d{4}\b'  # +1 123 456 7890
            ]
            for pattern in phone_patterns:
                matches = re.findall(pattern, text)
                if matches:
                    return matches[0]
        
        return ""

    def _extract_location(self, resume: Dict[str, Any]) -> str:
        """Extract location from resume"""
        location_fields = ['location', 'address', 'city', 'residence']
        for field in location_fields:
            if field in resume and resume[field]:
                return resume[field]
        
        # Try to extract from text
        text = resume.get('text', '') or resume.get('content', '') or resume.get('parsed_text', '')
        if text:
            # Look for city, state patterns
            location_pattern = r'\b[A-Z][a-z]+,\s*[A-Z]{2}\b'
            matches = re.findall(location_pattern, text)
            if matches:
                return matches[0]
        
        return ""

    def _extract_linkedin(self, resume: Dict[str, Any]) -> str:
        """Extract LinkedIn URL from resume"""
        if 'linkedin' in resume and resume['linkedin']:
            return resume['linkedin']
        
        text = resume.get('text', '') or resume.get('content', '') or resume.get('parsed_text', '')
        if text:
            linkedin_pattern = r'linkedin\.com/in/[\w-]+'
            matches = re.findall(linkedin_pattern, text)
            if matches:
                return f"https://{matches[0]}"
        
        return ""

    def _extract_portfolio(self, resume: Dict[str, Any]) -> str:
        """Extract portfolio URL from resume"""
        portfolio_fields = ['portfolio', 'website', 'personal_website']
        for field in portfolio_fields:
            if field in resume and resume[field]:
                return resume[field]
        
        return ""

    def _extract_github(self, resume: Dict[str, Any]) -> str:
        """Extract GitHub URL from resume"""
        if 'github' in resume and resume['github']:
            return resume['github']
        
        text = resume.get('text', '') or resume.get('content', '') or resume.get('parsed_text', '')
        if text:
            github_pattern = r'github\.com/[\w-]+'
            matches = re.findall(github_pattern, text)
            if matches:
                return f"https://{matches[0]}"
        
        return ""

    def _create_pdf_resume(self, enhanced_resume: Dict[str, Any], filepath: str):
        """Create PDF resume using ReportLab"""
        print(f"🔄 Creating PDF resume at: {filepath}")
        # Ensure styles and reportlab platypus classes are available.
        self._setup_custom_styles()

        try:
            import importlib
            platypus = importlib.import_module('reportlab.platypus')
            SimpleDocTemplate = getattr(platypus, 'SimpleDocTemplate')
            Paragraph = getattr(platypus, 'Paragraph')
            Spacer = getattr(platypus, 'Spacer')
            Table = getattr(platypus, 'Table')
            TableStyle = getattr(platypus, 'TableStyle')
            PageBreak = getattr(platypus, 'PageBreak')

            pagesizes = importlib.import_module('reportlab.lib.pagesizes')
            letter = getattr(pagesizes, 'letter')

            units_mod = importlib.import_module('reportlab.lib.units')
            inch = getattr(units_mod, 'inch')
        except Exception as e:
            print("❌ reportlab is required to build PDFs but is not installed:", e)
            raise

        # Expose these names at module level so helper methods can use them
        globals()['SimpleDocTemplate'] = SimpleDocTemplate
        globals()['Paragraph'] = Paragraph
        globals()['Spacer'] = Spacer
        globals()['Table'] = Table
        globals()['TableStyle'] = TableStyle
        globals()['PageBreak'] = PageBreak
        globals()['letter'] = letter
        globals()['inch'] = inch

        doc = SimpleDocTemplate(
            filepath,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch
        )
        
        elements = []

        try:
            # Header and contact
            print("🔄 Adding header section...")
            self._add_header_section(elements, enhanced_resume)
            print("✅ Header section completed")

            print("🔄 Adding contact section...")
            self._add_contact_section(elements, enhanced_resume)
            print("✅ Contact section completed")

            # If concrete suggestions exist, produce a focused suggestions-only layout
            concrete = enhanced_resume.get('concrete_suggestions', {})
            concrete_bullets = []
            if isinstance(concrete, dict):
                concrete_bullets = concrete.get('bullets', [])

            # If force_suggestions_only is set on the generator, always produce suggestions-only layout
            if getattr(self, 'force_suggestions_only', False) or concrete_bullets:
                print("🔄 Adding focused suggestions-only section...")
                self._add_suggestions_only_section(elements, enhanced_resume)
                print("✅ Suggestions-only section completed")
            else:
                # Professional Summary
                print("🔄 Adding summary section...")
                self._add_summary_section(elements, enhanced_resume)
                print("✅ Summary section completed")

                # Skills
                print("🔄 Adding skills section...")
                self._add_skills_section(elements, enhanced_resume)
                print("✅ Skills section completed")

                # Experience
                print("🔄 Adding experience section...")
                self._add_experience_section(elements, enhanced_resume)
                print("✅ Experience section completed")

                # Education
                print("🔄 Adding education section...")
                self._add_education_section(elements, enhanced_resume)
                print("✅ Education section completed")

            # AI Recommendations (if enabled)
            if enhanced_resume.get('ai_recommendations'):
                print("🔄 Adding recommendations section...")
                self._add_recommendations_section(elements, enhanced_resume)
                print("✅ Recommendations section completed")

            # Build PDF
            print("🔄 Building final PDF...")
            doc.build(elements)
            print("✅ PDF build completed successfully")

        except Exception as e:
            print(f"❌ Error in PDF creation: {str(e)}")
            print(f"📍 Error type: {type(e).__name__}")
            raise e

    def _add_header_section(self, elements: List, resume: Dict[str, Any]):
        """Add header with name"""
        name = resume.get('name', 'Professional Resume')
        # Ensure name is a string
        if not isinstance(name, str):
            name = str(name) if name else 'Professional Resume'
        elements.append(Paragraph(name, self.styles['ResumeHeader']))
        elements.append(Spacer(1, 6))

    def _add_contact_section(self, elements: List, resume: Dict[str, Any]):
        """Add contact information"""
        contact_info = []
        
        if resume.get('email'):
            contact_info.append(resume['email'])
        if resume.get('phone'):
            contact_info.append(resume['phone'])
        if resume.get('location'):
            contact_info.append(resume['location'])
        if resume.get('linkedin'):
            contact_info.append(f"LinkedIn: {resume['linkedin']}")
        
        if contact_info:
            # Ensure all contact info items are strings
            contact_info = [str(item) if item else '' for item in contact_info]
            contact_text = " | ".join(contact_info)
            elements.append(Paragraph(contact_text, self.styles['ContactInfo']))
            elements.append(Spacer(1, 12))

    def _add_summary_section(self, elements: List, resume: Dict[str, Any]):
        """Add professional summary"""
        summary = resume.get('summary', '')
        print(f"🔍 DEBUG summary - type: {type(summary)}, value: {summary}")
        if not summary:
            return

        # If summary is structured (dict from enhancer), prefer the enhanced text
        summary_text = ''
        extra_suggestions = []
        if isinstance(summary, dict):
            # Prefer 'enhanced' > 'original'
            if isinstance(summary.get('enhanced'), str) and summary.get('enhanced'):
                summary_text = summary.get('enhanced')
            elif isinstance(summary.get('original'), str) and summary.get('original'):
                summary_text = summary.get('original')
            else:
                # Fallback: try to serialize concise info
                summary_text = summary.get('original') or summary.get('enhanced') or str(summary)

            # Capture suggestions if present
            if summary.get('suggestions'):
                extra_suggestions = summary.get('suggestions') if isinstance(summary.get('suggestions'), list) else [str(summary.get('suggestions'))]
        else:
            # Not a dict — make sure it's a string
            summary_text = str(summary)

        # Final trimming
        if summary_text:
            summary_text = summary_text.strip()

        print(f"🔍 DEBUG summary after conversion - type: {type(summary_text)}, value: {summary_text[:120]}...")
        elements.append(Paragraph("PROFESSIONAL SUMMARY", self.styles.get('ResumeSubHeader', self.styles.get('Heading1'))))
        elements.append(Paragraph(summary_text, self.styles.get('ResumeBody', self.styles.get('Normal'))))
        elements.append(Spacer(1, 12))

        # Render a short list of suggestions if available
        if extra_suggestions:
            to_show = extra_suggestions[:5]
            elements.append(Paragraph("Suggested improvements:", self.styles.get('ResumeBody', self.styles.get('Normal'))))
            for s in to_show:
                elements.append(Paragraph(f"• {str(s)}", self.styles.get('BulletPoint', self.styles.get('Normal'))))
            elements.append(Spacer(1, 8))

    def _add_skills_section(self, elements: List, resume: Dict[str, Any]):
        """Add skills section"""
        skills = resume.get('skills', [])

        # If skills is an enhanced dict, use its original_skills
        if isinstance(skills, dict):
            skills_list = skills.get('original_skills', [])
        else:
            skills_list = skills or []

        # Normalize
        if not isinstance(skills_list, list):
            skills_list = [str(skills_list)] if skills_list else []
        skills_list = [str(s).strip() for s in skills_list if s]

        if not skills_list:
            return

        elements.append(Paragraph("CORE COMPETENCIES", self.styles.get('ResumeSubHeader', self.styles.get('Heading1'))))
        skills_text = " • ".join(skills_list[:15])
        elements.append(Paragraph(skills_text, self.styles.get('ResumeBody', self.styles.get('Normal'))))
        elements.append(Spacer(1, 12))

    def _add_experience_section(self, elements: List, resume: Dict[str, Any]):
        """Add work experience"""
        experience = resume.get('experience', [])

        # Support multiple shapes: a dict with 'positions' (enhanced format) or a list
        if isinstance(experience, dict) and 'positions' in experience:
            positions = experience.get('positions', [])
        else:
            positions = experience or []

        if not positions:
            return

        elements.append(Paragraph("PROFESSIONAL EXPERIENCE", self.styles.get('ResumeSubHeader', self.styles.get('Heading1'))))

        for exp in positions:
            # If exp is a plain string, render as a single bullet/paragraph
            if isinstance(exp, str):
                desc = exp.strip()
                if desc:
                    elements.append(Paragraph(f"• {desc}", self.styles.get('BulletPoint', self.styles.get('Normal'))))
                    elements.append(Spacer(1, 8))
                continue

            # If exp is not a dict, stringify it safely
            if not isinstance(exp, dict):
                text = str(exp)
                elements.append(Paragraph(f"• {text}", self.styles.get('BulletPoint', self.styles.get('Normal'))))
                elements.append(Spacer(1, 8))
                continue

            # Job title and company
            title = exp.get('title', exp.get('position', 'Position'))
            company = exp.get('company', exp.get('organization', exp.get('employer', 'Company')))
            dates = exp.get('dates', exp.get('duration', ''))

            # Ensure all variables are strings
            title = str(title) if title else 'Position'
            company = str(company) if company else 'Company'
            dates = str(dates) if dates else ''

            job_header = f"<b>{title}</b> | {company}"
            if dates:
                job_header += f" | {dates}"

            elements.append(Paragraph(job_header, self.styles.get('ResumeBody', self.styles.get('Normal'))))

            # Job description
            description = exp.get('description', exp.get('responsibilities', ''))
            if description:
                # Ensure description is a string
                if not isinstance(description, str):
                    description = str(description)

                # Split into bullet points if needed
                if '•' in description or '\n' in description:
                    for line in description.split('\n'):
                        if line.strip():
                            elements.append(Paragraph(f"• {line.strip()}", self.styles.get('BulletPoint', self.styles.get('Normal'))))
                else:
                    elements.append(Paragraph(f"• {description}", self.styles.get('BulletPoint', self.styles.get('Normal'))))

            elements.append(Spacer(1, 8))

    def _add_education_section(self, elements: List, resume: Dict[str, Any]):
        """Add education section"""
        education = resume.get('education', [])

        # Support multiple shapes: dict with 'degrees' or list
        if isinstance(education, dict) and 'degrees' in education:
            degrees = education.get('degrees', [])
        else:
            degrees = education or []

        if not degrees:
            return

        elements.append(Paragraph("EDUCATION", self.styles.get('ResumeSubHeader', self.styles.get('Heading1'))))

        for edu in degrees:
            if isinstance(edu, str):
                text = edu.strip()
                if text:
                    elements.append(Paragraph(text, self.styles.get('ResumeBody', self.styles.get('Normal'))))
                    elements.append(Spacer(1, 6))
                continue

            if not isinstance(edu, dict):
                elements.append(Paragraph(str(edu), self.styles.get('ResumeBody', self.styles.get('Normal'))))
                elements.append(Spacer(1, 6))
                continue

            degree = edu.get('degree') or edu.get('title') or ''
            school = edu.get('school') or edu.get('institution') or edu.get('organization') or ''
            year = edu.get('year') or edu.get('graduation_year') or ''

            degree = str(degree).strip() if degree else ''
            school = str(school).strip() if school else ''
            year = str(year).strip() if year else ''

            edu_text = ''
            if degree:
                edu_text = f"<b>{degree}</b>"
            if school:
                edu_text = f"{edu_text} | {school}" if edu_text else school
            if year:
                edu_text = f"{edu_text} | {year}" if edu_text else year

            if not edu_text:
                edu_text = str(edu)

            elements.append(Paragraph(edu_text, self.styles.get('ResumeBody', self.styles.get('Normal'))))
            elements.append(Spacer(1, 6))

        elements.append(Spacer(1, 8))

    def _add_recommendations_section(self, elements: List, resume: Dict[str, Any]):
        """Add AI recommendations section"""
        # Prefer concrete suggestions if available
        concrete = resume.get('concrete_suggestions', {})
        recommendations = resume.get('ai_recommendations', {})

        if not concrete and not recommendations:
            return

        elements.append(Spacer(1, 12))
        elements.append(Paragraph("AI-POWERED RECOMMENDATIONS", self.styles.get('ResumeSubHeader', self.styles.get('Heading1'))))

        # NOTE: concrete 'Suggested resume lines' (copyable resume bullets) are intentionally
        # not rendered here. The user requested to remove the copy-paste resume lines section
        # and only keep the suggested improvements. Concrete bullets remain available in the
        # returned JSON under 'concrete_suggestions' but are not printed in the PDF/report.
        bullets = []

        # If no concrete bullets, fall back to listing missing keywords/skills succinctly
        if not bullets and recommendations:
            if recommendations.get('missing_keywords'):
                elements.append(Paragraph("<b>Recommended Keywords to Add:</b>", self.styles.get('ResumeBody', self.styles.get('Normal'))))
                keywords = recommendations['missing_keywords']
                if isinstance(keywords, list):
                    keywords = [str(k) if k else '' for k in keywords]
                    keywords_text = ", ".join(keywords)
                else:
                    keywords_text = str(keywords) if keywords else ''
                elements.append(Paragraph(keywords_text, self.styles.get('BulletPoint', self.styles.get('Normal'))))

            if recommendations.get('recommended_skills'):
                elements.append(Paragraph("<b>Skills to Develop:</b>", self.styles.get('ResumeBody', self.styles.get('Normal'))))
                skills = recommendations['recommended_skills']
                if isinstance(skills, list):
                    skills = [str(s) if s else '' for s in skills]
                    skills_text = ", ".join(skills)
                else:
                    skills_text = str(skills) if skills else ''
                elements.append(Paragraph(skills_text, self.styles.get('BulletPoint', self.styles.get('Normal'))))

        # Also include short optimization tips if provided (but avoid generic advice duplication)
        optimization = recommendations.get('optimization_tips', [])
        if optimization and not bullets:
            elements.append(Paragraph("<b>Optimization Tips:</b>", self.styles.get('ResumeBody', self.styles.get('Normal'))))
            if isinstance(optimization, list):
                for tip in optimization[:8]:
                    elements.append(Paragraph(f"• {str(tip)}", self.styles.get('BulletPoint', self.styles.get('Normal'))))
            else:
                elements.append(Paragraph(f"• {str(optimization)}", self.styles.get('BulletPoint', self.styles.get('Normal'))))

    def _add_suggestions_only_section(self, elements: List, resume: Dict[str, Any]):
        """Render a focused suggestions-only layout with topic-level, non-copyable suggestions.

        Per user request: do NOT include a suggested professional summary or literal copy-paste resume lines here.
        Instead, present concise topical suggestions (what to emphasize, what projects to describe, and how to quantify).
        """
        elements.append(Spacer(1, 12))
        elements.append(Paragraph("SUGGESTED IMPROVEMENTS", self.styles.get('ResumeSubHeader', self.styles.get('Heading1'))))

        # Build topic-level suggestions from analysis and skills
        analysis = resume.get('analysis', {}) or {}
        missing_keywords = analysis.get('missing_keywords', []) if isinstance(analysis, dict) else []
        missing_skills = []
        skills_field = resume.get('skills', {})
        if isinstance(skills_field, dict):
            missing_skills = skills_field.get('missing_skills', [])
        elif isinstance(skills_field, list):
            missing_skills = []

        topics: List[str] = []
        def add_topic(t: str):
            t = str(t).strip()
            if t and t not in topics:
                topics.append(t)

        # phrase style selection (default, short, technical, role)
        style = getattr(self, 'phrase_style', 'default') or 'default'

        for s in missing_skills:
            token = str(s).strip()
            if not token:
                continue
            if style == 'short':
                add_topic(f"Highlight {token} projects; quantify impact.")
            elif style == 'technical':
                add_topic(f"Demonstrate production use of {token} (tools, scale, metrics) and list specific technologies used.")
            elif style == 'role':
                add_topic(f"Show experience performing {token}-related responsibilities with outcomes and metrics.")
            else:
                add_topic(f"Emphasize hands-on experience with {token}: describe the project context, your role, tools used, and measurable outcomes.")

        for k in missing_keywords:
            token = str(k).strip()
            if not token:
                continue
            role_like = (' ' in token.lower()) or any(sub in token.lower() for sub in ('analyst', 'engineer', 'specialist', 'manager'))
            if style == 'short':
                if role_like:
                    add_topic(f"Describe a project as {token}; focus on responsibilities and outcomes.")
                else:
                    add_topic(f"Include project-level usage of {token} and quantify the result.")
            elif style == 'technical':
                if role_like:
                    add_topic(f"Detail a {token} role: systems, tools, and measurable improvements (latency, uptime, cost).")
                else:
                    add_topic(f"List concrete examples of {token} usage in production, including tooling and metrics.")
            elif style == 'role':
                add_topic(f"Describe a project where you worked as {token}: responsibilities, deliverables, and measurable impact.")
            else:
                if role_like:
                    add_topic(f"Describe a project where you served as {token}: responsibilities, deliverables, and measurable impact.")
                else:
                    add_topic(f"Show specific usage of {token} in a project and quantify the result.")

        # Add general high-value guidance
        if style == 'short':
            add_topic("Quantify achievements; use strong action verbs.")
            add_topic("Group tools in Skills and mention one project per tool.")
        elif style == 'technical':
            add_topic("Quantify impact (MTTR, latency, throughput) and include toolchain details.")
            add_topic("Prefer specific tech mentions (AWS EC2, EKS, Terraform, Prometheus) with outcomes.")
        else:
            add_topic("Quantify achievements where possible (e.g., reduced MTTR by X%, handled Y incidents/month, improved coverage by Z%).")
            add_topic("Start bullets with strong action verbs and focus on measurable impact rather than duties.")
            add_topic("Group and label tools/technologies in a Skills or Tools section; for each tool mention a project where it was used.")

        # Render topics (limit to reasonable number)
        for t in topics[:16]:
            elements.append(Paragraph(f"• {t}", self.styles.get('BulletPoint', self.styles.get('Normal'))))
        elements.append(Spacer(1, 8))


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Run resume suggestion generator (print JSON or create suggestions-only PDF)')
    parser.add_argument('-i', '--input', help='Path to resume file (JSON or TXT). If omitted, a sample resume is used.')
    parser.add_argument('-j', '--jobdesc', help='Job description text or path to a text file', default='')
    parser.add_argument('-a', '--analysis', help='Path to a JSON file providing analysis results (optional)', default='')
    parser.add_argument('-o', '--output', help='Output file path (for JSON or PDF). If omitted, prints JSON to stdout or uses suggestions_only_TIMESTAMP.pdf for PDF', default='')
    parser.add_argument('-f', '--format', choices=['json', 'pdf'], default='json', help='Output format')
    parser.add_argument('-s', '--style', choices=['default', 'short', 'technical', 'role'], default='default', help='Suggestion phrasing style')
    parser.add_argument('--suggestions-only', action='store_true', help='Force suggestions-only layout in generated PDF')
    parser.add_argument('--force', action='store_true', help='Overwrite output file if exists')

    args = parser.parse_args()

    gen = ResumeGenerator()
    gen.phrase_style = args.style
    gen.force_suggestions_only = bool(args.suggestions_only)

    # Load input resume
    parsed_resume = None
    if args.input:
        inp = args.input
        if os.path.isfile(inp):
            if inp.lower().endswith('.json'):
                with open(inp, 'r', encoding='utf-8') as fh:
                    try:
                        parsed_resume = json.load(fh)
                    except Exception as e:
                        print('❌ Failed to load JSON resume:', e)
                        parsed_resume = {'raw_text': ''}
            else:
                # treat as text
                with open(inp, 'r', encoding='utf-8') as fh:
                    parsed_resume = {'raw_text': fh.read()}
        else:
            print('⚠️ Input path not found; using sample resume')

    # If no parsed_resume provided, use the sample
    if not parsed_resume:
        parsed_resume = {
            'name': 'Jane Doe',
            'email': 'jane.doe@example.com',
            'skills': ['Python', 'Docker', 'Splunk'],
            'experience': [
                {'title': 'Site Reliability Engineer', 'company': 'Acme Corp', 'dates': '2019 - Present', 'description': 'Managed production services and on-call rotations.'}
            ],
            'education': [
                {'degree': 'BSc Computer Science', 'school': 'State University', 'year': '2016'}
            ]
        }

    # Load job description
    jobdesc = ''
    if args.jobdesc:
        if os.path.isfile(args.jobdesc):
            with open(args.jobdesc, 'r', encoding='utf-8') as fh:
                jobdesc = fh.read()
        else:
            jobdesc = args.jobdesc

    # Load analysis results if provided
    analysis_results = {}
    if args.analysis:
        if os.path.isfile(args.analysis):
            try:
                with open(args.analysis, 'r', encoding='utf-8') as fh:
                    analysis_results = json.load(fh)
            except Exception as e:
                print('❌ Failed to load analysis JSON:', e)
                analysis_results = {}
        else:
            print('⚠️ Analysis path not found; proceeding without analysis')

    # Generate enhanced data
    enhanced = gen._extract_and_enhance_all_data(parsed_resume, jobdesc, analysis_results or {})

    # Output
    if args.format == 'json':
        out = {
            'ai_recommendations': enhanced.get('ai_recommendations'),
            'concrete_suggestions': enhanced.get('concrete_suggestions'),
            'topical_suggestions_sample': enhanced.get('suggestions')[:12] if enhanced.get('suggestions') else []
        }
        if args.output:
            if os.path.exists(args.output) and not args.force:
                print('❌ Output file exists; use --force to overwrite')
            else:
                with open(args.output, 'w', encoding='utf-8') as fh:
                    json.dump(out, fh, indent=2)
                print('✅ Wrote JSON output to', args.output)
        else:
            print(json.dumps(out, indent=2))

    else:  # pdf
        outpath = args.output or os.path.join(os.getcwd(), f"suggestions_only_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf")
        if os.path.exists(outpath) and not args.force:
            print('❌ Output file exists; use --force to overwrite')
        else:
            # Force the PDF creation to use suggestions-only layout by ensuring concrete_suggestions exists
            if not enhanced.get('concrete_suggestions'):
                enhanced['concrete_suggestions'] = {'bullets': ['__SUGGESTIONS_ONLY__']}
            try:
                gen._create_pdf_resume(enhanced, outpath)
                print('✅ Generated PDF:', outpath)
            except Exception as e:
                print('❌ PDF generation failed:', e)
                print('Hint: install reportlab (pip install reportlab) to enable PDF creation.')