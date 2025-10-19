import os
import PyPDF2
from docx import Document
from typing import Dict, Optional

class ResumeParserService:
    """Service for parsing PDF and DOCX resume files"""
    
    def __init__(self):
        self.supported_formats = ['pdf', 'docx']
    
    def parse_resume(self, file_path: str, file_type: str) -> Dict[str, any]:
        """
        Parse resume file and extract text content
        
        Args:
            file_path: Path to the resume file
            file_type: Type of file (pdf or docx)
            
        Returns:
            Dictionary with parsed content and metadata
        """
        if file_type not in self.supported_formats:
            raise ValueError(f"Unsupported file type: {file_type}")
        
        if file_type == 'pdf':
            return self._parse_pdf(file_path)
        elif file_type == 'docx':
            return self._parse_docx(file_path)
    
    def _parse_pdf(self, file_path: str) -> Dict[str, any]:
        """Parse PDF resume using PyPDF2"""
        try:
            text_content = []
            metadata = {}
            
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Extract metadata
                metadata['num_pages'] = len(pdf_reader.pages)
                
                # Extract text from all pages
                for page_num, page in enumerate(pdf_reader.pages):
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(page_text)
                
                full_text = '\n'.join(text_content)
                
                return {
                    'success': True,
                    'text': full_text,
                    'metadata': metadata,
                    'word_count': len(full_text.split()),
                    'char_count': len(full_text)
                }
        
        except Exception as e:
            return {
                'success': False,
                'error': f"Failed to parse PDF: {str(e)}",
                'text': None,
                'metadata': {}
            }
    
    def _parse_docx(self, file_path: str) -> Dict[str, any]:
        """Parse DOCX resume using python-docx"""
        try:
            doc = Document(file_path)
            
            # Extract text from paragraphs
            paragraphs = [paragraph.text for paragraph in doc.paragraphs if paragraph.text.strip()]
            
            # Extract text from tables
            table_text = []
            for table in doc.tables:
                for row in table.rows:
                    row_text = [cell.text for cell in row.cells]
                    table_text.append(' | '.join(row_text))
            
            # Combine all text
            full_text = '\n'.join(paragraphs + table_text)
            
            metadata = {
                'num_paragraphs': len(paragraphs),
                'num_tables': len(doc.tables)
            }
            
            return {
                'success': True,
                'text': full_text,
                'metadata': metadata,
                'word_count': len(full_text.split()),
                'char_count': len(full_text)
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': f"Failed to parse DOCX: {str(e)}",
                'text': None,
                'metadata': {}
            }
    
    def validate_resume_content(self, text: str) -> Dict[str, any]:
        """
        Validate if the parsed text looks like a valid resume
        
        Args:
            text: Extracted resume text
            
        Returns:
            Validation results
        """
        issues = []
        warnings = []
        
        if not text or len(text.strip()) < 50:
            issues.append("Resume content is too short or empty")
        
        if len(text.split()) < 100:
            warnings.append("Resume seems short (less than 100 words)")
        
        # Check for common resume sections
        text_lower = text.lower()
        has_email = '@' in text
        has_phone = any(char.isdigit() for char in text)
        
        if not has_email:
            warnings.append("No email address detected")
        
        if not has_phone:
            warnings.append("No phone number detected")
        
        return {
            'is_valid': len(issues) == 0,
            'issues': issues,
            'warnings': warnings,
            'has_email': has_email,
            'has_phone': has_phone
        }
