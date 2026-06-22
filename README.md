# AI Resume Analyser

An AI-powered tool to analyze resumes and provide feedback for improvement. This command-line application helps job seekers optimize their resumes for both human recruiters and Applicant Tracking Systems (ATS).

## Features

- 📊 **Comprehensive Analysis**: Evaluates resume sections, content, formatting, and keyword optimization
- 🎯 **ATS Optimization**: Checks for important keywords that help resumes pass automated screening
- 💡 **Actionable Feedback**: Provides specific suggestions for improvement
- 📄 **Multiple Formats**: Supports TXT, PDF, and DOCX file formats
- 📈 **Scoring System**: Gives you an overall score and section-by-section breakdown
- 🔍 **Detailed Reports**: Identifies strengths, weaknesses, and missing keywords

## Installation

1. Clone this repository:
   ```bash
   gh repo clone AchuthkrishnanR/ai-resume-analyser
   cd ai-resume-analyser
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) For PDF and DOCX support, install additional dependencies:
   ```bash
   pip install PyPDF2 python-docx
   ```

## Usage

### Basic Usage

Analyze a resume from a text file:
```bash
python main.py --file resume.txt
```

Analyze resume text directly:
```bash
python main.py --text "Your resume text here"
```

### Options

```
  --file, -f FILE       Path to resume file (txt, pdf, docx)
  --text, -t TEXT       Resume text directly as input
  --format FORMAT       Format of the resume file (txt, pdf, docx) [default: txt]
  --output, -o FORMAT   Output format (text, json) [default: text]
  --verbose, -v         Enable verbose output
  -h, --help            Show this help message
```

### Examples

Analyze a PDF resume:
```bash
python main.py --file resume.pdf --format pdf
```

Get JSON output for programmatic use:
```bash
python main.py --file resume.txt --output json
```

Use verbose mode to see detailed processing:
```bash
python main.py --file resume.txt --verbose
```

## Understanding Your Results

### Overall Score (0-100)
- **90-100**: Excellent resume
- **80-89**: Strong resume with minor improvements needed
- **70-79**: Good resume needing some work
- **60-69**: Fair resume requiring significant improvements
- **Below 60**: Needs major revision

### Section Scores
Each resume section (Experience, Education, Skills, etc.) is scored individually to show where you excel and where you need improvement.

### Feedback & Suggestions
- **Feedback**: Observations about your resume's current state
- **Suggestions**: Actionable steps to improve your resume

## How It Works

The analyzer evaluates your resume across several dimensions:

1. **Section Completeness**: Checks for essential resume sections (Experience, Education, Skills)
2. **Content Quality**: Looks for action verbs, quantifiable achievements, and relevant details
3. **Formatting**: Assesses readability, consistency, and ATS-friendliness
4. **Keyword Optimization**: Identifies important industry keywords and suggests additions
5. **Length Analysis**: Ensures your resume is appropriately detailed but concise

## Supported File Formats

- **TXT**: Plain text files (UTF-8 encoded)
- **PDF**: Portable Document Format (requires PyPDF2)
- **DOCX**: Microsoft Word Document (requires python-docx)

## Privacy & Security

- Your resume data is processed locally and never sent to any external servers
- The analysis runs entirely on your machine
- No data is stored or shared after processing

## Customization

You can customize the analyzer by modifying:
- `analyzer.py`: Adjust scoring algorithms, section detection, or keyword lists
- `utils.py`: Add support for additional file formats or improve text extraction

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Inspired by resume best practices and ATS optimization techniques
- Built with Python and open-source libraries
- Created to help job seekers present their best selves to potential employers