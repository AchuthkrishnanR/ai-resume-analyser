"""
Resume Analyzer Core Logic
Contains the ResumeAnalyzer class that performs resume analysis.
"""

import re
import json
import math
from typing import Dict, List, Tuple, Optional
from collections import Counter

class ResumeAnalyzer:
    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.common_sections = [
            'summary', 'objective', 'experience', 'work experience', 'employment',
            'education', 'skills', 'technical skills', 'projects', 'certifications',
            'awards', 'publications', 'references', 'volunteer', 'leadership'
        ]

        # Common ATS-friendly keywords by category
        self.ats_keywords = {
            'technical': [
                'python', 'java', 'javascript', 'sql', 'aws', 'azure', 'docker',
                'kubernetes', 'git', 'agile', 'scrum', 'rest', 'api', 'microservices',
                'machine learning', 'data analysis', 'tensorflow', 'pytorch', 'react',
                'node.js', 'django', 'spring', 'hibernate', 'linux', 'unix'
            ],
            'soft_skills': [
                'leadership', 'communication', 'teamwork', 'problem solving',
                'analytical', 'creative', 'organized', 'detail-oriented',
                'time management', 'critical thinking', 'adaptability'
            ],
            'action_verbs': [
                'managed', 'led', 'developed', 'created', 'implemented',
                'designed', 'optimized', 'increased', 'reduced', 'achieved',
                'built', 'launched', 'improved', 'streamlined', 'coordinated'
            ]
        }

        # Flatten all keywords for easy searching
        self.all_keywords = []
        for category in self.ats_keywords.values():
            self.all_keywords.extend(category)

    def analyze(self, resume_text: str) -> Dict:
        """
        Perform comprehensive resume analysis.

        Args:
            resume_text: The resume text to analyze

        Returns:
            Dictionary containing analysis results
        """
        if self.verbose:
            print("Starting resume analysis...")

        # Basic metrics
        word_count = len(resume_text.split())
        estimated_pages = max(1, word_count // 250)  # Assuming ~250 words per page

        # Section analysis
        section_scores = self._analyze_sections(resume_text)

        # Content analysis
        content_score = self._analyze_content(resume_text)

        # Formatting analysis
        format_score = self._analyze_formatting(resume_text)

        # Keyword analysis
        keyword_results = self._analyze_keywords(resume_text)

        # Calculate overall score (weighted average)
        weights = {
            'sections': 0.3,
            'content': 0.25,
            'formatting': 0.2,
            'keywords': 0.25
        }

        section_avg = sum(section_scores.values()) / len(section_scores) if section_scores else 0
        overall_score = (
            weights['sections'] * section_avg +
            weights['content'] * content_score +
            weights['formatting'] * format_score +
            weights['keywords'] * keyword_results['score']
        )

        # Generate feedback and suggestions
        feedback = self._generate_feedback(
            section_scores, content_score, format_score, keyword_results, word_count
        )

        suggestions = self._generate_suggestions(
            section_scores, content_score, format_score, keyword_results, word_count
        )

        results = {
            'overall_score': round(overall_score, 1),
            'word_count': word_count,
            'estimated_pages': estimated_pages,
            'section_scores': section_scores,
            'content_score': round(content_score, 1),
            'formatting_score': round(format_score, 1),
            'keyword_score': round(keyword_results['score'], 1),
            'keywords_found': keyword_results['found'],
            'missing_keywords': keyword_results['missing'],
            'feedback': feedback,
            'suggestions': suggestions
        }

        if self.verbose:
            print("Analysis complete.")

        return results

    def _analyze_sections(self, text: str) -> Dict[str, float]:
        """Analyze resume sections for completeness and quality."""
        text_lower = text.lower()
        section_scores = {}

        # Essential sections that should be present
        essential_sections = ['experience', 'education', 'skills']
        recommended_sections = ['summary', 'projects', 'certifications']

        for section in self.common_sections:
            # Look for section headers (various formats)
            patterns = [
                rf'{section.upper()}:',
                rf'{section.title()}:',
                rf'{section}:\n',
                rf'\n{section.upper()}\n',
                rf'\n{section.title()}\n',
                rf'{section.upper()}\n{'-' * len(section)}',
                rf'{section.title()}\n{'-' * len(section)}'
            ]

            found = any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)

            if found:
                # Check if section has substantial content
                section_content = self._extract_section_content(text, section)
                content_score = min(100, len(section_content.split()) * 2)  # 2 points per word, max 100
                section_scores[section] = min(content_score, 100)
            else:
                section_scores[section] = 0 if section in essential_sections else 50  # Partial credit for non-essential

        return section_scores

    def _extract_section_content(self, text: str, section: str) -> str:
        """Extract content under a specific section header."""
        # Simple implementation - in reality this would be more sophisticated
        lines = text.split('\n')
        section_found = False
        content_lines = []

        for line in lines:
            line_lower = line.strip().lower()
            if any(keyword in line_lower for keyword in [section, section.upper(), section.title()]):
                if ':' in line or len(line.strip()) < len(section) + 5:  # Likely a header
                    section_found = True
                    continue
            elif section_found and line.strip() == '':
                # Empty line might indicate end of section
                break
            elif section_found:
                content_lines.append(line)

        return ' '.join(content_lines)

    def _analyze_content(self, text: str) -> float:
        """Analyze resume content quality."""
        score = 50  # Base score

        # Check for action verbs
        action_verbs_found = sum(1 for verb in self.ats_keywords['action_verbs']
                                if re.search(rf'\b{verb}\b', text, re.IGNORECASE))
        if action_verbs_found >= 5:
            score += 15
        elif action_verbs_found >= 2:
            score += 10

        # Check for quantifiable achievements
        numbers = re.findall(r'\b\d+(?:\.\d+)?%?\b', text)
        if len(numbers) >= 3:
            score += 15
        elif len(numbers) >= 1:
            score += 10

        # Check for appropriate length (not too short, not too long)
        word_count = len(text.split())
        if 200 <= word_count <= 800:
            score += 10
        elif 150 <= word_count < 200 or 800 < word_count <= 1000:
            score += 5

        # Check for contact information
        if re.search(r'\b[\w\.-]+@[\w\.-]+\.\w{2,4}\b', text):  # Email
            score += 5
        if re.search(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', text):  # Phone
            score += 5

        return min(score, 100)

    def _analyze_formatting(self, text: str) -> float:
        """Analyze resume formatting."""
        score = 70  # Base score for having text

        lines = text.split('\n')
        non_empty_lines = [line for line in lines if line.strip()]

        # Check for consistent formatting
        if len(non_empty_lines) > 0:
            # Check for bullet points or consistent indentation
            bullet_lines = sum(1 for line in non_empty_lines
                             if line.strip().startswith(('•', '-', '*', '○')) or
                                re.match(r'^\d+\.', line.strip()))
            if bullet_lines > len(non_empty_lines) * 0.3:  # At least 30% bullet points
                score += 15

        # Check for reasonable line lengths (not too long)
        avg_line_length = sum(len(line) for line in non_empty_lines) / len(non_empty_lines) if non_empty_lines else 0
        if 20 <= avg_line_length <= 80:
            score += 10
        elif avg_line_length < 20 or avg_line_length > 120:
            score -= 10

        # Check for excessive capitalization (might indicate poor formatting)
        caps_ratio = sum(1 for c in text if c.isupper()) / len(text) if text else 0
        if caps_ratio < 0.1:  # Less than 10% uppercase is good
            score += 5
        elif caps_ratio > 0.3:  # More than 30% uppercase is bad
            score -= 10

        return max(0, min(score, 100))

    def _analyze_keywords(self, text: str) -> Dict:
        """Analyze keyword presence for ATS optimization."""
        text_lower = text.lower()

        found_keywords = []
        missing_keywords = []

        for keyword in self.all_keywords:
            if re.search(rf'\b{re.escape(keyword)}\b', text_lower):
                found_keywords.append(keyword)
            else:
                missing_keywords.append(keyword)

        # Score based on percentage of important keywords found
        # Focus more on technical and action verbs for scoring
        important_keywords = self.ats_keywords['technical'] + self.ats_keywords['action_verbs']
        important_found = sum(1 for kw in important_keywords
                             if re.search(rf'\b{re.escape(kw)}\b', text_lower))
        important_total = len(important_keywords)

        if important_total > 0:
            score = (important_found / important_total) * 100
        else:
            score = 0

        return {
            'score': score,
            'found': found_keywords,
            'missing': missing_keywords[:20]  # Limit output
        }

    def _generate_feedback(self, section_scores: Dict, content_score: float,
                          format_score: float, keyword_results: Dict, word_count: int) -> List[str]:
        """Generate feedback based on analysis."""
        feedback = []

        # Section feedback
        weak_sections = [section for section, score in section_scores.items() if score < 60]
        if weak_sections:
            feedback.append(f"Weak sections detected: {', '.join(weak_sections[:3])}. Consider strengthening these areas.")

        # Content feedback
        if content_score < 60:
            feedback.append("Content could be improved with more action verbs and quantifiable achievements.")

        # Formatting feedback
        if format_score < 60:
            feedback.append("Formatting issues detected. Ensure consistent structure and readable formatting.")

        # Keyword feedback
        if keyword_results['score'] < 50:
            feedback.append("Resume may lack important keywords for Applicant Tracking Systems (ATS).")

        # Length feedback
        if word_count < 150:
            feedback.append("Resume appears too short. Consider adding more detail about your experience.")
        elif word_count > 1000:
            feedback.append("Resume may be too long. Aim for conciseness (ideally 1-2 pages).")

        # Positive feedback
        strong_sections = [section for section, score in section_scores.items() if score >= 80]
        if strong_sections:
            feedback.append(f"Strong sections: {', '.join(strong_sections[:3])}. Keep up the good work here!")

        if content_score >= 80:
            feedback.append("Good use of action verbs and quantifiable achievements.")

        if format_score >= 80:
            feedback.append("Good formatting and structure.")

        if keyword_results['score'] >= 70:
            feedback.append("Good keyword optimization for ATS systems.")

        return feedback if feedback else ["Resume analysis complete. No major issues detected."]

    def _generate_suggestions(self, section_scores: Dict, content_score: float,
                             format_score: float, keyword_results: Dict, word_count: int) -> List[str]:
        """Generate suggestions for improvement."""
        suggestions = []

        # Section suggestions
        essential_sections = ['experience', 'education', 'skills']
        for section in essential_sections:
            if section_scores.get(section, 0) < 60:
                suggestions.append(f"Add or improve the {section} section with more specific details.")

        # Content suggestions
        if content_score < 70:
            suggestions.append("Use more strong action verbs (e.g., 'managed', 'developed', 'improved') to describe your accomplishments.")
            suggestions.append("Include quantifiable results (percentages, dollar amounts, timeframes) to demonstrate impact.")

        # Formatting suggestions
        if format_score < 70:
            suggestions.append("Use consistent formatting: same font sizes, bullet styles, and spacing throughout.")
            suggestions.append("Ensure clear section headers and adequate white space for readability.")

        # Keyword suggestions
        if keyword_results['score'] < 60:
            missing_tech = [kw for kw in keyword_results['missing'][:10]
                           if kw in self.ats_keywords['technical']]
            if missing_tech:
                suggestions.append(f"Consider adding relevant technical keywords: {', '.join(missing_tech[:5])}")

        # General suggestions
        if word_count < 200:
            suggestions.append("Expand on your work experience with more detailed descriptions of your responsibilities and achievements.")

        suggestions.append("Proofread carefully for spelling and grammar errors.")
        suggestions.append("Tailor your resume for each job application by highlighting relevant skills and experience.")

        return suggestions[:8]  # Limit to top 8 suggestions

def load_resume_text(file_path: str, format_type: str) -> str:
    """
    Load resume text from various file formats.

    Args:
        file_path: Path to the resume file
        format_type: File format (txt, pdf, docx)

    Returns:
        Extracted text from the file
    """
    if format_type == 'txt':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    elif format_type == 'pdf':
        try:
            import PyPDF2
            text = ""
            with open(file_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text
        except ImportError:
            raise ImportError("PyPDF2 is required for PDF support. Install with: pip install PyPDF2")
    elif format_type == 'docx':
        try:
            import docx
            doc = docx.Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except ImportError:
            raise ImportError("python-docx is required for DOCX support. Install with: pip install python-docx")
    else:
        raise ValueError(f"Unsupported format: {format_type}")

# For testing purposes
if __name__ == "__main__":
    # Sample resume text for testing
    sample_resume = """
    JOHN DOE
    john.doe@email.com | (555) 123-4567 | LinkedIn: linkedin.com/in/johndoe

    SUMMARY
    Experienced software engineer with 5 years of experience in web development and cloud technologies.

    EXPERIENCE
    Senior Software Engineer | Tech Company Inc. | Jan 2020 - Present
    • Developed and maintained web applications using React and Node.js
    • Improved application performance by 30% through code optimization
    • Led a team of 4 developers in implementing microservices architecture
    • Collaborated with cross-functional teams to deliver projects on schedule

    Software Engineer | StartupXYZ | Jun 2017 - Dec 2019
    • Built RESTful APIs using Python and Django
    • Deployed applications to AWS using Docker and Kubernetes
    • Reduced server costs by 25% through resource optimization

    EDUCATION
    Bachelor of Science in Computer Science
    University of Technology | Graduated: May 2017

    SKILLS
    Languages: Python, JavaScript, Java, SQL
    Frameworks: React, Node.js, Django, Spring
    Tools: Git, Docker, Kubernetes, AWS, Jenkins
    """

    analyzer = ResumeAnalyzer(verbose=True)
    results = analyzer.analyze(sample_resume)

    print("Sample Analysis Results:")
    print(json.dumps(results, indent=2))