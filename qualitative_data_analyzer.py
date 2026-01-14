#!/usr/bin/env python3
"""
Qualitative Data Analyzer
A comprehensive tool for analyzing qualitative research data including interviews,
focus groups, open-ended survey responses, field notes, and other text-based data.
"""

import re
import os
import sys
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import argparse


class QualitativeDataAnalyzer:
    """Main class for analyzing qualitative research data."""

    def __init__(self):
        """Initialize the analyzer."""
        self.data = []
        self.codes = defaultdict(list)  # code -> list of text segments
        self.themes = defaultdict(list)  # theme -> list of codes
        self.memos = []  # researcher memos
        self.codebook = {}  # code -> description

        # Emotion/sentiment keywords
        self.emotion_lexicon = {
            'positive': [
                'happy', 'joy', 'excited', 'great', 'wonderful', 'excellent',
                'love', 'amazing', 'fantastic', 'delighted', 'pleased', 'satisfied',
                'grateful', 'proud', 'optimistic', 'hopeful', 'confident', 'enthusiastic'
            ],
            'negative': [
                'sad', 'angry', 'frustrated', 'disappointed', 'upset', 'worried',
                'anxious', 'depressed', 'unhappy', 'miserable', 'terrible', 'awful',
                'hate', 'annoyed', 'irritated', 'discouraged', 'pessimistic', 'hopeless'
            ],
            'fear': [
                'afraid', 'scared', 'fearful', 'terrified', 'nervous', 'worried',
                'anxious', 'frightened', 'panicked', 'concerned', 'uneasy', 'threatened'
            ],
            'surprise': [
                'surprised', 'shocked', 'amazed', 'astonished', 'unexpected',
                'startled', 'stunned', 'incredible', 'unbelievable'
            ],
            'confusion': [
                'confused', 'puzzled', 'uncertain', 'unclear', 'bewildered',
                'perplexed', 'ambiguous', 'mixed', 'conflicted'
            ]
        }

        # Common qualitative research patterns
        self.research_patterns = {
            'experience': r'\b(?:experience[ds]?|went through|encountered|faced)\b',
            'feeling': r'\b(?:feel[s]?|felt|feeling|emotion[s]?|emotional)\b',
            'belief': r'\b(?:believe[s]?|think[s]?|thought|opinion|view|perspective)\b',
            'challenge': r'\b(?:challenge[s]?|difficult[y]?|struggle[s]?|problem[s]?|issue[s]?)\b',
            'benefit': r'\b(?:benefit[s]?|advantage[s]?|positive|helpful|useful)\b',
            'change': r'\b(?:change[ds]?|transform[ed]?|shift[ed]?|different|became)\b',
            'relationship': r'\b(?:relationship[s]?|connection[s]?|interact(?:ion)?[s]?|with others)\b',
            'time': r'\b(?:when|while|during|before|after|now|then|always|never|often|sometimes)\b',
        }

    def load_data(self, filepath, data_type='interview'):
        """
        Load qualitative data from a file.

        Args:
            filepath: Path to the data file
            data_type: Type of data (interview, focus_group, survey, field_notes, etc.)
        """
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            # Split into segments based on data type
            segments = self._segment_data(content, data_type)

            for segment in segments:
                self.data.append({
                    'text': segment,
                    'source': filepath,
                    'type': data_type,
                    'codes': [],
                    'timestamp': datetime.now().isoformat()
                })

            return True
        except Exception as e:
            print(f"Error loading file {filepath}: {e}")
            return False

    def _segment_data(self, content, data_type):
        """Segment data based on type."""
        if data_type == 'interview':
            # Split by speaker turns or paragraphs
            segments = re.split(r'\n\n+|\n(?=[A-Z][a-z]*:)', content)
        elif data_type == 'focus_group':
            # Similar to interview
            segments = re.split(r'\n\n+|\n(?=[A-Z][a-z]*:)', content)
        elif data_type == 'survey':
            # Split by question/response pairs
            segments = re.split(r'\n\n+|Q\d+:', content)
        elif data_type == 'field_notes':
            # Split by date/time stamps or paragraphs
            segments = re.split(r'\n\n+|\n(?=\d{1,2}/\d{1,2}|\d{4}-\d{2}-\d{2})', content)
        else:
            # Default: split by paragraphs
            segments = content.split('\n\n')

        # Clean and filter segments
        segments = [s.strip() for s in segments if s.strip() and len(s.strip()) > 20]
        return segments

    def auto_code(self, code_definitions=None):
        """
        Automatically code data based on keyword patterns.

        Args:
            code_definitions: Dict of code_name -> list of keywords/patterns
        """
        if code_definitions is None:
            code_definitions = self.research_patterns

        for idx, item in enumerate(self.data):
            text_lower = item['text'].lower()

            for code_name, pattern in code_definitions.items():
                if isinstance(pattern, str):
                    # Regex pattern
                    if re.search(pattern, text_lower):
                        self.add_code(code_name, idx, item['text'])
                elif isinstance(pattern, list):
                    # List of keywords
                    for keyword in pattern:
                        if keyword.lower() in text_lower:
                            self.add_code(code_name, idx, item['text'])
                            break

    def add_code(self, code_name, segment_idx, text_excerpt=None):
        """Add a code to a text segment."""
        if text_excerpt is None and segment_idx < len(self.data):
            text_excerpt = self.data[segment_idx]['text'][:200]

        self.codes[code_name].append({
            'segment_idx': segment_idx,
            'text': text_excerpt
        })

        if segment_idx < len(self.data):
            if code_name not in self.data[segment_idx]['codes']:
                self.data[segment_idx]['codes'].append(code_name)

    def add_theme(self, theme_name, code_list):
        """Group codes into themes."""
        self.themes[theme_name] = code_list

    def add_memo(self, memo_text, related_codes=None):
        """Add a researcher memo."""
        self.memos.append({
            'text': memo_text,
            'codes': related_codes or [],
            'timestamp': datetime.now().isoformat()
        })

    def define_code(self, code_name, description):
        """Add a code definition to the codebook."""
        self.codebook[code_name] = description

    def analyze_sentiment(self):
        """Analyze emotional tone of the data."""
        sentiment_results = {
            'overall': Counter(),
            'by_segment': []
        }

        for item in self.data:
            text_lower = item['text'].lower()
            words = re.findall(r'\b\w+\b', text_lower)

            segment_emotions = Counter()

            for emotion_type, keywords in self.emotion_lexicon.items():
                count = sum(1 for word in words if word in keywords)
                if count > 0:
                    segment_emotions[emotion_type] = count
                    sentiment_results['overall'][emotion_type] += count

            sentiment_results['by_segment'].append({
                'text': item['text'][:100] + '...',
                'emotions': dict(segment_emotions),
                'dominant_emotion': segment_emotions.most_common(1)[0][0] if segment_emotions else 'neutral'
            })

        return sentiment_results

    def extract_themes(self, min_frequency=3):
        """Extract potential themes from frequently occurring codes."""
        code_frequencies = Counter()

        for code_name, occurrences in self.codes.items():
            code_frequencies[code_name] = len(occurrences)

        # Identify high-frequency codes as potential themes
        potential_themes = {
            code: freq for code, freq in code_frequencies.items()
            if freq >= min_frequency
        }

        return potential_themes

    def co_occurrence_analysis(self):
        """Analyze which codes co-occur in the same segments."""
        co_occurrences = Counter()

        for item in self.data:
            codes_in_segment = item['codes']

            # Find all pairs of codes that appear together
            for i, code1 in enumerate(codes_in_segment):
                for code2 in codes_in_segment[i+1:]:
                    pair = tuple(sorted([code1, code2]))
                    co_occurrences[pair] += 1

        return co_occurrences

    def generate_word_frequency(self, top_n=50, exclude_common=True):
        """Generate word frequency analysis."""
        common_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'could', 'should', 'may', 'might', 'can', 'this', 'that', 'these',
            'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which',
            'who', 'when', 'where', 'why', 'how', 'all', 'each', 'every', 'both',
            'few', 'more', 'most', 'other', 'some', 'such', 'than', 'too', 'very',
            'just', 'about', 'into', 'through', 'over', 'after', 'before', 'between',
            'my', 'your', 'his', 'her', 'our', 'their', 'me', 'him', 'us', 'them'
        }

        all_text = ' '.join([item['text'] for item in self.data])
        words = re.findall(r'\b[a-z]{3,}\b', all_text.lower())

        if exclude_common:
            words = [w for w in words if w not in common_words]

        return Counter(words).most_common(top_n)

    def generate_report(self, output_format='text'):
        """Generate comprehensive analysis report."""
        report = {
            'metadata': {
                'analysis_date': datetime.now().isoformat(),
                'total_segments': len(self.data),
                'total_codes': len(self.codes),
                'total_themes': len(self.themes),
                'data_sources': list(set([item['source'] for item in self.data]))
            },
            'coding_summary': {},
            'theme_summary': {},
            'sentiment_analysis': {},
            'word_frequency': {},
            'co_occurrences': {}
        }

        # Coding summary
        for code, occurrences in self.codes.items():
            report['coding_summary'][code] = {
                'frequency': len(occurrences),
                'percentage': (len(occurrences) / len(self.data) * 100) if self.data else 0,
                'definition': self.codebook.get(code, 'Not defined'),
                'examples': [occ['text'][:150] + '...' for occ in occurrences[:3]]
            }

        # Theme summary
        for theme, codes in self.themes.items():
            report['theme_summary'][theme] = {
                'codes': codes,
                'total_segments': sum(len(self.codes.get(code, [])) for code in codes)
            }

        # Sentiment analysis
        report['sentiment_analysis'] = self.analyze_sentiment()

        # Word frequency
        report['word_frequency'] = dict(self.generate_word_frequency(30))

        # Co-occurrences
        co_occur = self.co_occurrence_analysis()
        report['co_occurrences'] = {
            f"{pair[0]} + {pair[1]}": count
            for pair, count in co_occur.most_common(10)
        }

        return report

    def print_report(self, report=None):
        """Print formatted analysis report."""
        if report is None:
            report = self.generate_report()

        print(f"\n{'='*80}")
        print("QUALITATIVE DATA ANALYSIS REPORT")
        print(f"{'='*80}\n")

        # Metadata
        print(f"{'='*80}")
        print("1. ANALYSIS OVERVIEW")
        print(f"{'='*80}")
        meta = report['metadata']
        print(f"Analysis Date: {meta['analysis_date']}")
        print(f"Total Data Segments: {meta['total_segments']}")
        print(f"Total Codes Applied: {meta['total_codes']}")
        print(f"Total Themes Identified: {meta['total_themes']}")
        print(f"Data Sources: {len(meta['data_sources'])}")
        for source in meta['data_sources']:
            print(f"  - {os.path.basename(source)}")

        # Coding summary
        print(f"\n{'='*80}")
        print("2. CODING SUMMARY")
        print(f"{'='*80}")

        sorted_codes = sorted(
            report['coding_summary'].items(),
            key=lambda x: x[1]['frequency'],
            reverse=True
        )

        for code, data in sorted_codes:
            print(f"\n{code.upper().replace('_', ' ')}")
            print(f"  Frequency: {data['frequency']} ({data['percentage']:.1f}% of segments)")
            print(f"  Definition: {data['definition']}")
            if data['examples']:
                print(f"  Example quotes:")
                for i, example in enumerate(data['examples'], 1):
                    print(f"    {i}. \"{example}\"")

        # Theme summary
        if report['theme_summary']:
            print(f"\n{'='*80}")
            print("3. THEMATIC ANALYSIS")
            print(f"{'='*80}")

            for theme, data in report['theme_summary'].items():
                print(f"\n{theme.upper().replace('_', ' ')}")
                print(f"  Related Codes: {', '.join(data['codes'])}")
                print(f"  Total Segments: {data['total_segments']}")

        # Sentiment analysis
        print(f"\n{'='*80}")
        print("4. EMOTIONAL TONE ANALYSIS")
        print(f"{'='*80}")

        sentiment = report['sentiment_analysis']['overall']
        if sentiment:
            print("\nOverall Emotional Indicators:")
            for emotion, count in sentiment.most_common():
                print(f"  {emotion.title()}: {count} mentions")

            print("\nSegment-Level Analysis:")
            emotion_distribution = Counter(
                seg['dominant_emotion']
                for seg in report['sentiment_analysis']['by_segment']
            )
            for emotion, count in emotion_distribution.most_common():
                percentage = (count / len(self.data) * 100) if self.data else 0
                print(f"  {emotion.title()}: {count} segments ({percentage:.1f}%)")
        else:
            print("\nNo clear emotional indicators detected.")

        # Word frequency
        print(f"\n{'='*80}")
        print("5. KEY TERMS & CONCEPTS")
        print(f"{'='*80}")
        print("\nMost Frequently Used Terms:")

        for i, (word, count) in enumerate(
            sorted(report['word_frequency'].items(), key=lambda x: x[1], reverse=True)[:20],
            1
        ):
            print(f"  {i:2d}. {word}: {count} occurrences")

        # Co-occurrences
        if report['co_occurrences']:
            print(f"\n{'='*80}")
            print("6. CODE CO-OCCURRENCE PATTERNS")
            print(f"{'='*80}")
            print("\nCodes that frequently appear together:")

            for pair, count in list(report['co_occurrences'].items())[:10]:
                print(f"  {pair}: {count} times")

        # Memos
        if self.memos:
            print(f"\n{'='*80}")
            print("7. RESEARCHER MEMOS")
            print(f"{'='*80}")

            for i, memo in enumerate(self.memos, 1):
                print(f"\nMemo {i} ({memo['timestamp']})")
                if memo['codes']:
                    print(f"  Related codes: {', '.join(memo['codes'])}")
                print(f"  {memo['text']}")

        print(f"\n{'='*80}")
        print("ANALYSIS COMPLETE")
        print(f"{'='*80}\n")

    def export_json(self, filepath):
        """Export analysis results to JSON."""
        report = self.generate_report()

        # Add full data for programmatic use
        export_data = {
            'report': report,
            'data': self.data,
            'codes': {k: [{'text': v['text']} for v in vals] for k, vals in self.codes.items()},
            'themes': dict(self.themes),
            'codebook': self.codebook,
            'memos': self.memos
        }

        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            print(f"Analysis exported to: {filepath}")
            return True
        except Exception as e:
            print(f"Error exporting to JSON: {e}")
            return False

    def export_csv(self, filepath):
        """Export coding results to CSV format."""
        import csv

        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Segment_ID', 'Source', 'Type', 'Text', 'Codes', 'Timestamp'])

                for idx, item in enumerate(self.data):
                    writer.writerow([
                        idx,
                        os.path.basename(item['source']),
                        item['type'],
                        item['text'][:500],  # Limit text length
                        '; '.join(item['codes']),
                        item['timestamp']
                    ])

            print(f"Data exported to CSV: {filepath}")
            return True
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False


def main():
    """Main function with CLI interface."""
    parser = argparse.ArgumentParser(
        description='Qualitative Data Analyzer - Analyze interviews, focus groups, and other qualitative data'
    )

    parser.add_argument('files', nargs='+', help='Data files to analyze')
    parser.add_argument('--type', default='interview',
                       choices=['interview', 'focus_group', 'survey', 'field_notes', 'other'],
                       help='Type of qualitative data')
    parser.add_argument('--export-json', help='Export results to JSON file')
    parser.add_argument('--export-csv', help='Export coded data to CSV file')
    parser.add_argument('--auto-code', action='store_true',
                       help='Automatically code data using built-in patterns')
    parser.add_argument('--custom-codes', help='JSON file with custom code definitions')

    args = parser.parse_args()

    # Create analyzer
    analyzer = QualitativeDataAnalyzer()

    # Load data files
    print(f"\nLoading {len(args.files)} file(s)...")
    for filepath in args.files:
        print(f"  Loading: {filepath}")
        analyzer.load_data(filepath, args.type)

    print(f"Loaded {len(analyzer.data)} data segments.\n")

    # Load custom codes if provided
    if args.custom_codes:
        try:
            with open(args.custom_codes, 'r') as f:
                custom_code_defs = json.load(f)
            print(f"Loaded custom code definitions from {args.custom_codes}")
        except Exception as e:
            print(f"Error loading custom codes: {e}")
            custom_code_defs = None
    else:
        custom_code_defs = None

    # Auto-code if requested
    if args.auto_code:
        print("Applying automatic coding...")
        analyzer.auto_code(custom_code_defs)

        # Also analyze sentiment
        print("Analyzing emotional tone...")

    # Generate and print report
    analyzer.print_report()

    # Export if requested
    if args.export_json:
        analyzer.export_json(args.export_json)

    if args.export_csv:
        analyzer.export_csv(args.export_csv)


if __name__ == "__main__":
    main()
