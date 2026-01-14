# Qualitative Data Analyzer

A comprehensive Python tool for analyzing qualitative research data including interviews, focus groups, open-ended survey responses, field notes, and other text-based qualitative data. This analyzer supports thematic coding, sentiment analysis, pattern detection, and advanced qualitative research methods.

## Features

### 1. **Flexible Data Loading**
- Supports multiple data types:
  - Interview transcripts
  - Focus group discussions
  - Open-ended survey responses
  - Field notes and observational data
  - Social media data
  - Case study documents
- Automatic text segmentation based on data type
- Multiple file processing in a single analysis

### 2. **Coding & Thematic Analysis**
- **Automatic coding** with built-in patterns for:
  - Experiences and events
  - Feelings and emotions
  - Beliefs and perspectives
  - Challenges and difficulties
  - Benefits and advantages
  - Changes and transformations
  - Relationships and interactions
  - Temporal patterns
- **Manual coding** support with custom code definitions
- **Codebook creation** with code descriptions
- **Theme development** by grouping related codes
- **Code frequency analysis**
- **Co-occurrence analysis** to identify codes that appear together

### 3. **Sentiment & Emotional Analysis**
- Analyzes emotional tone across data
- Detects emotions including:
  - Positive emotions (happy, excited, grateful, etc.)
  - Negative emotions (sad, frustrated, disappointed, etc.)
  - Fear and anxiety
  - Surprise
  - Confusion and uncertainty
- Segment-level emotional analysis
- Overall emotional distribution

### 4. **Pattern Recognition**
- Identifies common qualitative research patterns:
  - Experience descriptions
  - Feeling expressions
  - Belief statements
  - Challenge narratives
  - Benefit descriptions
  - Change indicators
  - Relationship mentions
  - Time references

### 5. **Text Analysis**
- Word frequency analysis with stop-word filtering
- Key term extraction
- Concept identification
- Context preservation

### 6. **Researcher Tools**
- **Memos**: Add analytical notes linked to codes
- **Codebook management**: Define and document codes
- **Theme organization**: Group codes into higher-level themes

### 7. **Comprehensive Reporting**
- Detailed analysis reports including:
  - Analysis overview and metadata
  - Coding summary with frequencies and examples
  - Thematic analysis
  - Emotional tone analysis
  - Key terms and concepts
  - Code co-occurrence patterns
  - Researcher memos
- Export options:
  - JSON (full structured data)
  - CSV (coded segments)
  - Text (formatted reports)

## Installation

### Requirements
- Python 3.6 or higher
- Standard library only (no external dependencies required)

### Optional Dependencies
For CSV export functionality:
```bash
# CSV module is part of Python standard library
# No additional installation needed
```

### Setup
```bash
# Clone or download the repository
cd GRE

# Make the script executable (optional)
chmod +x qualitative_data_analyzer.py
```

## Usage

### Basic Analysis

Analyze a single interview transcript:
```bash
python qualitative_data_analyzer.py interview.txt --type interview
```

### Multiple Files

Analyze multiple files at once:
```bash
python qualitative_data_analyzer.py file1.txt file2.txt file3.txt --type interview
```

### Automatic Coding

Apply automatic coding with built-in patterns:
```bash
python qualitative_data_analyzer.py data.txt --type interview --auto-code
```

### Export Results

Export to JSON:
```bash
python qualitative_data_analyzer.py data.txt --auto-code --export-json results.json
```

Export to CSV:
```bash
python qualitative_data_analyzer.py data.txt --auto-code --export-csv coded_data.csv
```

Both formats:
```bash
python qualitative_data_analyzer.py data.txt --type focus_group --auto-code \
    --export-json analysis.json --export-csv coded_segments.csv
```

### Custom Code Definitions

Create a JSON file with your custom codes:

**custom_codes.json:**
```json
{
  "empowerment": ["empowered", "control", "agency", "autonomy", "self-determination"],
  "barrier": ["obstacle", "barrier", "prevented", "blocked", "hindered"],
  "support": ["support", "helped", "assisted", "encouraged", "facilitated"],
  "identity": ["who I am", "identity", "sense of self", "my values"]
}
```

Use custom codes:
```bash
python qualitative_data_analyzer.py data.txt --custom-codes custom_codes.json --auto-code
```

## Command Line Options

```
positional arguments:
  files                 Data files to analyze

optional arguments:
  -h, --help            Show help message
  --type {interview,focus_group,survey,field_notes,other}
                        Type of qualitative data (default: interview)
  --auto-code          Automatically code data using built-in patterns
  --custom-codes FILE  JSON file with custom code definitions
  --export-json FILE   Export results to JSON file
  --export-csv FILE    Export coded data to CSV file
```

## Data File Preparation

### Recommended Format

#### Interview Transcripts
```
Interviewer: Can you tell me about your experience?

Participant: Well, it was really challenging at first. I felt overwhelmed
by all the new information, but gradually I started to understand the system
better. The support from my colleagues was crucial.

Interviewer: What kind of support did they provide?

Participant: They were always available to answer questions and showed me
the ropes. It made a huge difference in my confidence level.
```

#### Focus Group Transcripts
```
Moderator: Let's discuss the new program. What are your initial thoughts?

Participant 1: I think it has a lot of potential, but there are some
concerns about implementation.

Participant 2: I agree. The concept is great, but we need more resources
to make it work effectively.

Participant 3: From my perspective, the training component is particularly
valuable. That's where I see the most benefit.
```

#### Survey Responses
```
Q1: Describe your experience with the service.

The service was helpful overall, though there were some delays in response
time. The staff were friendly and knowledgeable.

Q2: What improvements would you suggest?

Better communication about timelines and more online resources would be
beneficial. A mobile app would also be convenient.
```

#### Field Notes
```
2025-01-14 10:30 AM - Community Center Observation

Observed approximately 20 individuals in the main room. The atmosphere was
welcoming and inclusive. Noticed strong social connections forming between
participants. Several people mentioned feeling comfortable and accepted.

The facilitator demonstrated excellent group management skills, ensuring
everyone had opportunities to contribute.
```

## Understanding the Output

### 1. Analysis Overview
- Shows total segments analyzed, codes applied, themes identified
- Lists all data sources included in the analysis

### 2. Coding Summary
For each code:
- **Frequency**: Number of times the code appears
- **Percentage**: Proportion of segments containing this code
- **Definition**: Code description from codebook
- **Example quotes**: Sample text segments with this code

### 3. Thematic Analysis
For each theme:
- Related codes grouped under the theme
- Total segments associated with the theme

### 4. Emotional Tone Analysis
- Overall emotional indicators across all data
- Segment-level emotion distribution
- Dominant emotions by percentage

### 5. Key Terms & Concepts
- Most frequently used terms (excluding common words)
- Ranked by frequency of occurrence

### 6. Code Co-occurrence Patterns
- Identifies which codes frequently appear together
- Helps identify relationships between concepts

### 7. Researcher Memos
- Displays analytical notes added during coding
- Shows related codes for each memo

## Programmatic Usage

### Python API

```python
from qualitative_data_analyzer import QualitativeDataAnalyzer

# Create analyzer
analyzer = QualitativeDataAnalyzer()

# Load data
analyzer.load_data('interview1.txt', data_type='interview')
analyzer.load_data('interview2.txt', data_type='interview')

# Define custom codes
analyzer.define_code('empowerment', 'Expressions of personal agency and control')
analyzer.define_code('barriers', 'Obstacles and challenges mentioned')

# Manual coding
analyzer.add_code('empowerment', 0)  # Add code to segment 0
analyzer.add_code('barriers', 2)     # Add code to segment 2

# Automatic coding
custom_patterns = {
    'empowerment': ['empowered', 'control', 'agency'],
    'barriers': ['obstacle', 'challenge', 'difficulty']
}
analyzer.auto_code(custom_patterns)

# Create themes
analyzer.add_theme('Personal_Growth', ['empowerment', 'confidence', 'learning'])
analyzer.add_theme('Challenges', ['barriers', 'struggle', 'difficulty'])

# Add memos
analyzer.add_memo(
    'Participants consistently mention support systems as crucial',
    related_codes=['support', 'relationships']
)

# Analyze sentiment
sentiment = analyzer.analyze_sentiment()

# Get word frequency
word_freq = analyzer.generate_word_frequency(top_n=30)

# Generate report
report = analyzer.generate_report()
analyzer.print_report(report)

# Export
analyzer.export_json('analysis_results.json')
analyzer.export_csv('coded_segments.csv')
```

### Advanced Analysis

```python
# Co-occurrence analysis
co_occur = analyzer.co_occurrence_analysis()
print("Codes that appear together:")
for pair, count in co_occur.most_common(5):
    print(f"  {pair[0]} + {pair[1]}: {count} times")

# Extract potential themes from high-frequency codes
potential_themes = analyzer.extract_themes(min_frequency=5)
print("High-frequency codes (potential themes):")
for code, freq in potential_themes.items():
    print(f"  {code}: {freq} occurrences")

# Access raw coded data
for code_name, occurrences in analyzer.codes.items():
    print(f"\n{code_name}:")
    for occ in occurrences[:2]:  # First 2 examples
        print(f"  Segment {occ['segment_idx']}: {occ['text'][:100]}...")
```

## Research Methodologies Supported

### Grounded Theory
- Inductive coding approach
- Code development from data
- Theoretical sampling through theme extraction
- Constant comparison via co-occurrence analysis

### Thematic Analysis
- Code identification and application
- Theme development and organization
- Pattern recognition across data
- Example extraction for each theme

### Content Analysis
- Frequency analysis of codes and keywords
- Quantitative summaries of qualitative data
- Pattern detection
- Systematic categorization

### Phenomenological Analysis
- Experience-focused coding
- Emotion and feeling analysis
- Meaning-making patterns
- Lived experience themes

### Narrative Analysis
- Temporal pattern detection
- Story element identification
- Change and transformation tracking
- Relationship mapping

## Use Cases

### Academic Research
- Dissertation and thesis analysis
- Qualitative research projects
- Mixed-methods studies
- Literature reviews and meta-synthesis

### Market Research
- Customer feedback analysis
- Focus group analysis
- User experience research
- Product feedback synthesis

### Program Evaluation
- Interview analysis for program assessment
- Participant feedback coding
- Impact evaluation
- Needs assessment

### Social Services
- Client interview analysis
- Case note coding
- Service feedback analysis
- Community needs assessment

### Healthcare Research
- Patient interview analysis
- Clinical observation coding
- Health behavior research
- Patient experience studies

## Tips for Best Results

### 1. Data Preparation
- Use plain text format (.txt)
- Maintain consistent formatting
- Include speaker labels for interviews
- Separate segments with blank lines
- Remove identifying information for privacy

### 2. Coding Strategy
- Start with automatic coding to identify patterns
- Review and refine codes manually
- Use descriptive code names
- Add definitions to your codebook
- Code consistently across all data

### 3. Theme Development
- Group related codes into themes
- Look for patterns in co-occurrence analysis
- Consider hierarchical relationships
- Use memos to document analytical decisions

### 4. Iterative Analysis
- Review coded segments for accuracy
- Refine codes and themes as patterns emerge
- Add new codes as you discover patterns
- Use memos to track analytical thinking

### 5. Quality Checks
- Review high-frequency codes for relevance
- Check co-occurrence patterns for meaning
- Validate codes with example quotes
- Ensure themes are well-supported

## Limitations

- Text-based analysis only (no audio/video analysis)
- English language optimized
- Requires UTF-8 encoded text files
- Pattern matching approach (may miss nuanced context)
- Works best with structured qualitative data

## Future Enhancements

Potential additions:
- Inter-coder reliability testing
- Visual network diagrams of code relationships
- Machine learning-based code suggestions
- Support for multiple languages
- Audio/video transcript integration
- Web-based interface
- Collaborative coding features
- Real-time analysis
- Integration with CAQDAS tools
- Advanced visualization options

## Comparison with Other Tools

### vs. NVivo / MAXQDA / Atlas.ti
**Advantages:**
- Free and open-source
- Command-line interface for automation
- Programmatic API for custom workflows
- No licensing costs
- Scriptable and extensible

**Limitations:**
- No graphical interface
- Fewer advanced visualization options
- No multimedia support (audio/video)
- No collaboration features

### Best For
- Researchers comfortable with command-line tools
- Budget-conscious projects
- Automated analysis workflows
- Programmatic/scripted analysis
- Teaching qualitative methods
- Quick exploratory analysis

## Examples

### Example 1: Basic Interview Analysis
```bash
python qualitative_data_analyzer.py interviews/*.txt \
    --type interview \
    --auto-code \
    --export-json interview_analysis.json
```

### Example 2: Focus Group with Custom Codes
```bash
python qualitative_data_analyzer.py focus_group_transcript.txt \
    --type focus_group \
    --custom-codes my_codes.json \
    --auto-code \
    --export-csv coded_data.csv
```

### Example 3: Multiple Survey Responses
```bash
python qualitative_data_analyzer.py survey_responses/*.txt \
    --type survey \
    --auto-code \
    --export-json survey_analysis.json \
    --export-csv survey_coded.csv
```

## Citation

If you use this tool in your research, please cite:

```
Qualitative Data Analyzer (2026). A Python tool for qualitative research data analysis.
Retrieved from: [Repository URL]
```

## Support & Contributing

### Getting Help
- Check this README for usage instructions
- Review example files and outputs
- Verify your data file formatting

### Contributing
Contributions welcome! Areas for contribution:
- Additional coding patterns
- Enhanced sentiment analysis
- New export formats
- Visualization features
- Multi-language support
- Documentation improvements

### Reporting Issues
- Provide example data (anonymized)
- Include full command used
- Share error messages
- Describe expected vs. actual behavior

## License

This tool is provided as-is for educational and research purposes.

## Acknowledgments

Built with standard Python libraries for maximum compatibility and ease of use.

---

**Version**: 1.0.0
**Last Updated**: January 2026
**Author**: Qualitative Data Analyzer Project
