# Song Analyzer - Comprehensive Audio and Lyrics Analysis Tool

A powerful Python tool for analyzing songs across multiple dimensions: lyrics, audio characteristics, current trends, commercial viability, and predicted reception. Perfect for songwriters, producers, A&R professionals, and music enthusiasts.

## 🎯 Features

### 📝 Lyrics Analysis
- **Sentiment Analysis**: Detect emotional tone (positive, negative, mixed, neutral)
- **Theme Identification**: Recognize 10+ major themes (love, heartbreak, party, empowerment, etc.)
- **Complexity Metrics**: Measure vocabulary richness and language complexity
- **Rhyme Scheme Detection**: Analyze rhyme patterns and density
- **Repetition Analysis**: Identify chorus, hooks, and repeated phrases
- **Word Statistics**: Count words, unique words, lines, and vocabulary richness

### 🎵 Audio Analysis
- **Genre Classification**: Identify music genre
- **Tempo/BPM**: Track beats per minute
- **Duration**: Analyze song length
- **Energy Level**: Determine song energy (low, moderate, high)
- **Mood Detection**: Identify overall mood (calm, balanced, energetic)
- **Key Detection**: Track musical key

### 📊 Trend Analysis
- **Trend Alignment Score**: Compare against 2025/2026 music trends
- **Current Trends**: Identify what's popular in the market
- **Genre Popularity**: Check if genre is trending
- **Optimal Duration**: Compare against preferred song lengths (2.5-4 minutes)
- **Repetition Sweet Spot**: Ensure catchiness without monotony (30-50%)
- **Complexity Balance**: Match current preference for moderate complexity

### 💡 Comprehensive Feedback
- **Commercial Viability Score**: 100-point scale rating (excellent, good, moderate, needs improvement)
- **Target Audience**: Age demographics, lifestyle preferences, listening contexts
- **Strengths**: What's working well in the song
- **Improvements**: Specific, actionable suggestions
- **Viability Factors**: Breakdown of what contributes to commercial success

### 🌟 Predicted Reception
- **Overall Reception**: Predict how audiences will respond
- **Platform Fit**: Suitability for Spotify, Apple Music, Radio, TikTok
- **Critical Reception**: Expected music critic response
- **Market Positioning**: Recommended release strategy (single, album track, indie)

## 🚀 Quick Start

### Basic Usage

```bash
# Analyze lyrics only (uses default audio settings)
python3 song_analyzer.py song.txt

# Analyze with audio metadata
python3 song_analyzer.py song.txt --audio-info pop:128:195:C
#                                            ↑   ↑   ↑   ↑
#                                          genre BPM sec key

# Export results to JSON
python3 song_analyzer.py song.txt --export results.json

# Full example with all options
python3 song_analyzer.py my_song.txt --audio-info "hip-hop:140:210:Am" --export analysis.json
```

### Audio Info Format

The `--audio-info` parameter accepts four values separated by colons:

```
--audio-info <genre>:<tempo>:<duration>:<key>
```

- **Genre**: pop, rock, hip-hop, r&b, country, electronic, indie, folk
- **Tempo**: BPM (beats per minute), e.g., 120
- **Duration**: Song length in seconds, e.g., 195 (3:15)
- **Key**: Musical key, e.g., C, Am, F#, Bbm

**Examples:**
```bash
--audio-info "pop:128:195:C"           # Pop song, 128 BPM, 3:15, C major
--audio-info "hip-hop:140:210:Am"      # Hip-hop, 140 BPM, 3:30, A minor
--audio-info "r&b:95:240:Eb"           # R&B, 95 BPM, 4:00, E-flat major
--audio-info "electronic:130:180:Dm"   # Electronic, 130 BPM, 3:00, D minor
```

## 📖 Detailed Examples

### Example 1: Quick Analysis

```bash
python3 song_analyzer.py example_song.txt
```

Output:
```
================================================================================
SONG ANALYSIS RESULTS
================================================================================

📝 LYRICS ANALYSIS
--------------------------------------------------------------------------------
Word Count: 264
Unique Words: 103
Vocabulary Richness: 39.02%

Sentiment: MIXED (score: 0.125)
Complexity: MODERATE
Rhyme Pattern: HIGH
Repetition Score: 60.4%

Top Themes:
  - Love: 8 mentions
  - Empowerment: 5 mentions
  - Party: 3 mentions

🎵 AUDIO ANALYSIS
--------------------------------------------------------------------------------
Genre: pop
Tempo: 128 BPM
Duration: 3:15
Energy Level: high
Mood: energetic

📊 TRENDS ANALYSIS
--------------------------------------------------------------------------------
Trend Alignment: 80.0% (HIGH)

Insights:
  ✓ Genre (pop) is currently trending
  ✓ Duration (3:15) is optimal
  ✓ Repetition level (60.4%) is in sweet spot
  ✓ Emotional balance (mixed sentiment) is on-trend
  ✓ Lyrical complexity is appropriate

💡 FEEDBACK
--------------------------------------------------------------------------------
Commercial Viability: 75.5% (GOOD)

✨ Strengths:
  • Rich and diverse vocabulary
  • Clear thematic focus on love
  • Well-balanced repetition and hooks
  • Strong rhyme structure
  • Strong alignment with current trends

🔧 Areas for Improvement:
  • Song is well-balanced - focus on production quality

🎯 Target Audience:
  Primary Age: 16-28 (Gen Z / Young Millennials)
  Lifestyle: Mainstream listeners, Radio audience, Streaming playlists
  Context: Workout playlists, Party/club, Road trips

🌟 PREDICTED RECEPTION
--------------------------------------------------------------------------------
Overall: STRONG
Description: High commercial potential with broad appeal
Market Position: Mainstream ready - commercial single potential

Platform Fit:
  - Spotify Playlists: HIGH
  - Apple Music: HIGH
  - Radio Airplay: GOOD
  - Tiktok Viral Potential: HIGH

================================================================================
```

### Example 2: Export to JSON

```bash
python3 song_analyzer.py my_ballad.txt --audio-info "r&b:75:220:Am" --export ballad_analysis.json
```

Creates a detailed JSON file with all analysis data for programmatic use.

## 📊 Analysis Components

### 1. Lyrics Analysis

**Sentiment Detection**
- Tracks positive words (love, happy, joy, beautiful, etc.)
- Tracks negative words (hurt, pain, cry, sad, etc.)
- Calculates sentiment score (-1.0 to +1.0)
- Labels: positive, negative, mixed, neutral

**Theme Identification** (10 themes)
- Love & Romance
- Heartbreak & Loss
- Party & Celebration
- Empowerment & Confidence
- Nostalgia & Memories
- Social Issues & Change
- Money & Wealth
- Success & Achievement
- Spirituality & Faith
- Rebellion & Freedom

**Complexity Metrics**
- Average word length
- Average line length
- Vocabulary richness (unique words / total words)
- Complexity levels: simple, moderate, complex

**Rhyme Scheme**
- Analyzes rhyming patterns
- Calculates rhyme density
- Patterns: low, moderate, high

**Repetition Analysis**
- Identifies repeated lines (chorus, hooks)
- Calculates repetition score (0-1)
- Lists top repeated phrases

### 2. Audio Analysis

**Genre Classification** (8 genres supported)
- Pop
- Rock
- Hip-Hop/Rap
- R&B/Soul
- Country
- Electronic/EDM
- Indie/Alternative
- Folk/Acoustic

**Tempo & Energy**
- BPM tracking
- Energy levels:
  - Low: < 90 BPM (calm mood)
  - Moderate: 90-120 BPM (balanced)
  - High: > 120 BPM (energetic)

### 3. Trend Analysis (2025/2026)

**Current Music Trends**
- Popular genres: Pop, Hip-Hop, R&B, Electronic
- Preferred length: 2.5-4 minutes (150-240 seconds)
- Repetition sweet spot: 30-50%
- Sentiment: Mixed emotions (authenticity)
- Complexity: Moderate (accessible but meaningful)
- Focus: Personal growth, mental health, authenticity

**Alignment Score**
- 0-100% score comparing your song to trends
- High (80%+): Strong trend alignment
- Moderate (50-79%): Decent alignment
- Low (<50%): Niche or trend-breaking

### 4. Commercial Viability Score

**Scoring Factors** (100-point scale)
- **Genre Popularity** (20 points): Trending vs niche genre
- **Trend Alignment** (30 points): How well it matches current trends
- **Lyrics Quality** (25 points): Vocabulary richness and depth
- **Catchiness** (15 points): Repetition and hook strength
- **Sentiment** (10 points): Emotional appeal

**Rating Levels**
- **Excellent** (80-100): High commercial potential
- **Good** (65-79): Strong prospects
- **Moderate** (50-64): Decent potential, needs work
- **Needs Improvement** (<50): Significant refinement needed

### 5. Target Audience

**Age Demographics**
- 16-28 (Gen Z / Young Millennials)
- 25-40 (Millennials)
- 30-50 (Older Millennials / Gen X)
- 18-35 (Young Adults - default)

**Lifestyle Preferences**
- Mainstream listeners vs niche audiences
- Urban culture vs suburban
- Alternative/indie scene
- Radio listeners vs streaming-only
- Festival-goers vs casual listeners

**Listening Contexts**
- Workout playlists
- Party/club
- Road trips
- Study sessions
- Relaxation
- Daily commute
- Background music

### 6. Reception Prediction

**Overall Reception Levels**
- **Strong**: High commercial potential, broad appeal
- **Positive**: Good reception in target demographic
- **Moderate**: Mixed reception, niche appeal
- **Limited**: Needs refinement for broader success

**Platform Fit Analysis**
- **Spotify/Apple Music Playlists**: High, Moderate, Low
- **Radio Airplay**: Good, Limited
- **TikTok Viral Potential**: High, Moderate, Low
- **Critical Reception**: Favorable, Mixed

**Market Positioning**
- Mainstream ready - commercial single potential
- Album track or genre-focused release
- Indie/underground circuit or needs development

## 🎨 Use Cases

### For Songwriters
- Get objective feedback on your lyrics
- Identify themes and emotional tone
- Understand target audience
- Improve commercial viability

### For Producers
- Analyze song structure and repetition
- Check tempo and energy alignment with genre
- Compare against current market trends
- Optimize for streaming platforms

### For A&R Professionals
- Quick commercial viability assessment
- Target audience identification
- Platform fit analysis
- Market positioning recommendations

### For Music Students
- Learn song structure analysis
- Study current music trends
- Understand commercial music factors
- Develop critical listening skills

## 📋 Requirements

### Basic Version (No Dependencies)
```bash
# Works out of the box with Python 3.6+
python3 song_analyzer.py song.txt
```

### Optional Enhancements

For future audio file analysis support:
```bash
pip install librosa         # Audio feature extraction
pip install pydub          # Audio file handling
pip install mutagen        # Metadata extraction
```

For advanced NLP features:
```bash
pip install nltk           # Advanced text analysis
pip install textblob       # Sentiment analysis
pip install pronouncing    # Enhanced rhyme detection
```

## 🔧 Customization

### Adding Custom Themes

Edit `song_analyzer.py` and add to the `themes` dictionary:

```python
self.themes = {
    'love': ['love', 'heart', 'kiss', ...],
    'custom_theme': ['keyword1', 'keyword2', ...],
}
```

### Adding Custom Genres

Add to the `genres` dictionary:

```python
self.genres = {
    'pop': ['catchy', 'chorus', ...],
    'new_genre': ['characteristic1', 'characteristic2', ...],
}
```

### Updating Trends

Modify the `current_trends` dictionary to reflect current year:

```python
self.current_trends = {
    'lyrical_themes': ['theme1', 'theme2', ...],
    'popular_genres': ['pop', 'hip-hop', ...],
    'preferred_length': (150, 240),  # seconds
    ...
}
```

## 📁 File Structure

```
GRE/
├── song_analyzer.py              # Main analyzer tool (800+ lines)
├── example_song.txt              # Example song lyrics
├── example_song_analysis.json    # Example JSON output
├── README_SONG_ANALYZER.md       # This file
└── requirements.txt              # Python dependencies
```

## 🎯 Output Formats

### Console Output
- Formatted, color-coded text output
- Easy to read sections
- Unicode emojis for visual appeal
- Perfect for quick analysis

### JSON Export
- Complete analysis data
- Structured format
- Easy to integrate with other tools
- Perfect for batch processing

**JSON Structure:**
```json
{
  "lyrics_analysis": {
    "sentiment": {...},
    "themes": {...},
    "complexity": {...},
    "rhyme_scheme": {...},
    "repetition": {...}
  },
  "audio_analysis": {...},
  "trends_analysis": {...},
  "feedback": {
    "commercial_viability": {...},
    "target_audience": {...},
    "strengths": [...],
    "areas_for_improvement": [...]
  },
  "predicted_reception": {...}
}
```

## 💡 Tips for Best Results

### Lyrics Input
- Include all verses, choruses, bridges
- Use line breaks to separate lines
- Include repeated sections (shows repetition analysis)
- Plain text format works best

### Audio Metadata
- Be accurate with BPM (use metronome or DAW)
- Measure actual duration in seconds
- Specify correct genre for better trend comparison
- Include musical key if known

### Interpreting Results
- **High viability doesn't guarantee success** - production quality matters
- **Low trend alignment isn't bad** - could indicate uniqueness
- **Use feedback as guidelines** - not strict rules
- **Consider your goals** - mainstream vs artistic expression
- **Multiple analyses** - analyze successful songs in your genre

## 🔄 Workflow Examples

### Workflow 1: Pre-Production Analysis
```bash
# 1. Write lyrics in text file
vim my_song_lyrics.txt

# 2. Run initial analysis
python3 song_analyzer.py my_song_lyrics.txt

# 3. Revise based on feedback

# 4. Analyze again and export
python3 song_analyzer.py my_song_lyrics.txt --export v2_analysis.json

# 5. Compare results
diff <(cat initial_analysis.json) <(cat v2_analysis.json)
```

### Workflow 2: Genre Exploration
```bash
# Analyze same lyrics as different genres
python3 song_analyzer.py lyrics.txt --audio-info "pop:128:180:C" --export pop_version.json
python3 song_analyzer.py lyrics.txt --audio-info "hip-hop:140:200:Am" --export hiphop_version.json
python3 song_analyzer.py lyrics.txt --audio-info "r&b:90:220:Eb" --export rnb_version.json

# Compare commercial viability across genres
```

### Workflow 3: Competitive Analysis
```bash
# Analyze your song
python3 song_analyzer.py my_song.txt --export my_song.json

# Analyze competitor songs
python3 song_analyzer.py hit_song_1.txt --export hit_1.json
python3 song_analyzer.py hit_song_2.txt --export hit_2.json

# Compare metrics to identify success patterns
```

## 🤝 Integration Examples

### Python Script Integration

```python
from song_analyzer import SongAnalyzer

# Initialize analyzer
analyzer = SongAnalyzer()

# Analyze song
with open('song.txt', 'r') as f:
    lyrics = f.read()

audio_info = {
    'genre': 'pop',
    'tempo': 128,
    'duration': 195,
    'key': 'C'
}

results = analyzer.analyze(lyrics, audio_info)

# Access specific metrics
viability = results['feedback']['commercial_viability']['score']
print(f"Commercial Viability: {viability}%")

# Export results
analyzer.export_results(results, 'output.json')
```

### Batch Processing

```python
import os
from song_analyzer import SongAnalyzer

analyzer = SongAnalyzer()
song_dir = 'songs/'

for filename in os.listdir(song_dir):
    if filename.endswith('.txt'):
        with open(os.path.join(song_dir, filename), 'r') as f:
            lyrics = f.read()

        results = analyzer.analyze(lyrics)
        output_file = filename.replace('.txt', '_analysis.json')
        analyzer.export_results(results, output_file)

        viability = results['feedback']['commercial_viability']['score']
        print(f"{filename}: {viability}% viability")
```

## 🎓 Understanding the Metrics

### What is Vocabulary Richness?
Unique words / Total words. Higher = more diverse vocabulary.
- < 30%: Repetitive (common in pop/hip-hop)
- 30-50%: Balanced
- > 50%: Very diverse (common in folk/indie)

### What is Trend Alignment?
How well your song matches 2025/2026 music trends.
- Genre popularity
- Song length
- Repetition balance
- Sentiment type
- Complexity level

### What is Commercial Viability?
Predicted commercial success potential based on:
- Trend alignment
- Lyrics quality
- Catchiness
- Genre popularity
- Sentiment appeal

### What is Reception Prediction?
Expected audience and critical response:
- Overall reception level
- Platform-specific fit
- Critical reception
- Market positioning

## 📞 Support & Feedback

### Common Issues

**Issue: Sentiment score seems off**
- Solution: The analyzer uses keyword matching. Complex metaphors may not be detected. Expand positive/negative word lists for better accuracy.

**Issue: Genre not recognized**
- Solution: Use one of the 8 supported genres. For subgenres, use the closest main genre.

**Issue: Repetition score very high**
- Solution: This is normal for pop songs with prominent choruses. 30-60% is typical.

### Feature Requests

Future enhancements planned:
- Direct audio file analysis (MP3, WAV, etc.)
- Advanced NLP with NLTK/spaCy
- Machine learning-based genre classification
- Melody analysis
- Chord progression analysis
- Multi-language support
- Web interface
- Batch processing CLI
- Comparative analysis tools

## 📄 License

This tool is part of the GRE Study Buddy project.

## 🙏 Acknowledgments

Inspired by music analysis needs in the modern streaming era. Built for songwriters, producers, and music professionals who want data-driven insights into their creative work.

---

**Version**: 1.0.0
**Last Updated**: January 2026
**Python**: 3.6+
**Status**: Production Ready ✅
