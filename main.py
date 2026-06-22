#!/usr/bin/env python3
"""
AI Resume Analyser - Main Application
A command-line tool to analyze resumes and provide AI-powered feedback.
"""

import argparse
import sys
import os
from analyzer import ResumeAnalyzer
from utils import load_resume_text

def main():
    parser = argparse.ArgumentParser(
        description="AI Resume Analyser - Analyze your resume and get feedback",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --file resume.txt
  python main.py --text "Your resume text here"
  python main.py --file resume.pdf --format pdf
        """
    )

    parser.add_argument(
        '--file', '-f',
        type=str,
        help='Path to resume file (txt, pdf, docx)'
    )

    parser.add_argument(
        '--text', '-t',
        type=str,
        help='Resume text directly as input'
    )

    parser.add_argument(
        '--format',
        choices=['txt', 'pdf', 'docx'],
        default='txt',
        help='Format of the resume file (default: txt)'
    )

    parser.add_argument(
        '--output', '-o',
        choices=['text', 'json'],
        default='text',
        help='Output format (default: text)'
    )

    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.file and not args.text:
        parser.error("Either --file or --text must be provided")

    if args.file and args.text:
        parser.error("Please provide either --file or --text, not both")

    # Load resume text
    try:
        if args.file:
            if not os.path.exists(args.file):
                print(f"Error: File '{args.file}' not found", file=sys.stderr)
                sys.exit(1)
            resume_text = load_resume_text(args.file, args.format)
        else:
            resume_text = args.text
    except Exception as e:
        print(f"Error loading resume: {e}", file=sys.stderr)
        sys.exit(1)

    if not resume_text.strip():
        print("Error: Resume text is empty", file=sys.stderr)
        sys.exit(1)

    # Analyze resume
    try:
        analyzer = ResumeAnalyzer(verbose=args.verbose)
        results = analyzer.analyze(resume_text)

        # Output results
        if args.output == 'json':
            import json
            print(json.dumps(results, indent=2))
        else:
            print_analysis_results(results)

    except Exception as e:
        print(f"Error during analysis: {e}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

def print_analysis_results(results):
    """Print analysis results in a human-readable format."""
    print("=" * 60)
    print("AI RESUME ANALYSIS REPORT")
    print("=" * 60)

    print(f"\n📊 Overall Score: {results['overall_score']}/100")
    print(f"📝 Word Count: {results['word_count']}")
    print(f"📄 Estimated Pages: {results['estimated_pages']}")

    print("\n📋 SECTION ANALYSIS:")
    for section, score in results['section_scores'].items():
        status = "✅" if score >= 80 else "⚠️" if score >= 60 else "❌"
        print(f"  {status} {section.title()}: {score}/100")

    print("\n🔍 DETAILED FEEDBACK:")
    for feedback in results['feedback']:
        print(f"  • {feedback}")

    print("\n💡 SUGGESTIONS FOR IMPROVEMENT:")
    for suggestion in results['suggestions']:
        print(f"  • {suggestion}")

    if results.get('keywords_found'):
        print("\n🔑 KEYWORDS FOUND:")
        print(f"  {', '.join(results['keywords_found'][:10])}{'...' if len(results['keywords_found']) > 10 else ''}")

    if results.get('missing_keywords'):
        print("\n⚠️  POTENTIALLY MISSING KEYWORDS:")
        print(f"  {', '.join(results['missing_keywords'][:10])}{'...' if len(results['missing_keywords']) > 10 else ''}")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()