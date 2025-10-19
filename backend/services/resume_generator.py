"""
Enhanced AI-Powered Resume Suggestion Generator
Creates comprehensive suggested resumes with highlighted recommendations and full data usage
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
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.colors import HexColor, black, white, red, blue, green, orange

class ResumeGenerator:
    """Enhanced AI-powered resume suggestion generator with comprehensive analysis"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom styles for the suggested resume template"""
        # Check if styles are already defined to avoid duplicates
        if 'ResumeHeader' in self.styles:
            return  # Styles already defined
            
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
        
        # ATS Score based suggestions
        ats_score = analysis.get('ats_score', 0)
        if ats_score < 70:
            suggestions.append(f"🎯 PRIORITY: Your ATS score is {ats_score}%. Focus on adding missing keywords and skills.")
        elif ats_score < 85:
            suggestions.append(f"📈 GOOD: Your ATS score is {ats_score}%. Small improvements can make it excellent.")
        else:
            suggestions.append(f"🌟 EXCELLENT: Your ATS score is {ats_score}%. You're well-optimized!")
        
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
            # Header section
            print("🔄 Adding header section...")
            self._add_header_section(elements, enhanced_resume)
            print("✅ Header section completed")
            
            # Contact info
            print("🔄 Adding contact section...")
            self._add_contact_section(elements, enhanced_resume)
            print("✅ Contact section completed")
            
            # Professional Summary
            print("🔄 Adding summary section...")
            self._add_summary_section(elements, enhanced_resume)
            print("✅ Summary section completed")
        except Exception as e:
            print(f"❌ Error in PDF section creation: {str(e)}")
            print(f"📍 Error type: {type(e).__name__}")
            raise e
        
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
        if summary:
            # Ensure summary is a string
            if not isinstance(summary, str):
                print(f"🔧 Converting summary from {type(summary)} to string")
                summary = str(summary) if summary else ''
            print(f"🔍 DEBUG summary after conversion - type: {type(summary)}, value: {summary[:100]}...")
            elements.append(Paragraph("PROFESSIONAL SUMMARY", self.styles['ResumeSubHeader']))
            elements.append(Paragraph(summary, self.styles['ResumeBody']))
            elements.append(Spacer(1, 12))

    def _add_skills_section(self, elements: List, resume: Dict[str, Any]):
        """Add skills section"""
        skills = resume.get('skills', [])
        if skills:
            elements.append(Paragraph("CORE COMPETENCIES", self.styles['ResumeSubHeader']))
            
            # Ensure skills is a list and all items are strings
            if not isinstance(skills, list):
                skills = [str(skills)] if skills else []
            else:
                skills = [str(skill) if skill else '' for skill in skills]
            
            # Create skills table for better formatting
            skills_text = " • ".join(skills[:15])  # Limit to 15 skills
            elements.append(Paragraph(skills_text, self.styles['ResumeBody']))
            elements.append(Spacer(1, 12))

    def _add_experience_section(self, elements: List, resume: Dict[str, Any]):
        """Add work experience"""
        experience = resume.get('experience', [])
        if experience:
            elements.append(Paragraph("PROFESSIONAL EXPERIENCE", self.styles['ResumeSubHeader']))
            
            for exp in experience:
                # Job title and company
                title = exp.get('title', 'Position')
                company = exp.get('company', 'Company')
                dates = exp.get('dates', '')
                
                # Ensure all variables are strings
                title = str(title) if title else 'Position'
                company = str(company) if company else 'Company'
                dates = str(dates) if dates else ''
                
                job_header = f"<b>{title}</b> | {company}"
                if dates:
                    job_header += f" | {dates}"
                
                elements.append(Paragraph(job_header, self.styles['ResumeBody']))
                
                # Job description
                description = exp.get('description', '')
                if description:
                    # Ensure description is a string
                    if not isinstance(description, str):
                        description = str(description)
                    
                    # Split into bullet points if needed
                    if '•' in description or '\n' in description:
                        for line in description.split('\n'):
                            if line.strip():
                                elements.append(Paragraph(f"• {line.strip()}", self.styles['BulletPoint']))
                    else:
                        elements.append(Paragraph(f"• {description}", self.styles['BulletPoint']))
                
                elements.append(Spacer(1, 8))

    def _add_education_section(self, elements: List, resume: Dict[str, Any]):
        """Add education section"""
        education = resume.get('education', [])
        if education:
            elements.append(Paragraph("EDUCATION", self.styles['ResumeSubHeader']))
            
            for edu in education:
                degree = edu.get('degree', 'Degree')
                school = edu.get('school', 'Institution')
                year = edu.get('year', '')
                
                # Ensure all variables are strings
                degree = str(degree) if degree else 'Degree'
                school = str(school) if school else 'Institution'
                year = str(year) if year else ''
                
                edu_text = f"<b>{degree}</b> | {school}"
                if year:
                    edu_text += f" | {year}"
                
                elements.append(Paragraph(edu_text, self.styles['ResumeBody']))
                elements.append(Spacer(1, 6))

    def _add_recommendations_section(self, elements: List, resume: Dict[str, Any]):
        """Add AI recommendations section"""
        recommendations = resume.get('ai_recommendations', {})
        if not recommendations:
            return
        
        elements.append(Spacer(1, 12))
        elements.append(Paragraph("AI-POWERED RECOMMENDATIONS", self.styles['ResumeSubHeader']))
        
        # Missing keywords
        if recommendations.get('missing_keywords'):
            elements.append(Paragraph("<b>Recommended Keywords to Add:</b>", self.styles['ResumeBody']))
            # Ensure keywords are strings
            keywords = recommendations['missing_keywords']
            if isinstance(keywords, list):
                keywords = [str(k) if k else '' for k in keywords]
                keywords_text = ", ".join(keywords)
            else:
                keywords_text = str(keywords) if keywords else ''
            elements.append(Paragraph(keywords_text, self.styles['BulletPoint']))
        
        # Recommended skills
        if recommendations.get('recommended_skills'):
            elements.append(Paragraph("<b>Skills to Develop:</b>", self.styles['ResumeBody']))
            # Ensure skills are strings
            skills = recommendations['recommended_skills']
            if isinstance(skills, list):
                skills = [str(s) if s else '' for s in skills]
                skills_text = ", ".join(skills)
            else:
                skills_text = str(skills) if skills else ''
            elements.append(Paragraph(skills_text, self.styles['BulletPoint']))
        
        # Optimization tips
        if recommendations.get('optimization_tips'):
            elements.append(Paragraph("<b>Optimization Tips:</b>", self.styles['ResumeBody']))
            tips = recommendations['optimization_tips']
            if isinstance(tips, list):
                for tip in tips:
                    tip_str = str(tip) if tip else ''
                    elements.append(Paragraph(f"• {tip_str}", self.styles['BulletPoint']))
            else:
                tip_str = str(tips) if tips else ''
                elements.append(Paragraph(f"• {tip_str}", self.styles['BulletPoint']))