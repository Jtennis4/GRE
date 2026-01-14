#!/usr/bin/env python3
"""
Song Analyzer - Comprehensive Audio and Lyrics Analysis Tool

Analyzes songs to provide insights on:
- Lyrics: sentiment, themes, complexity, rhyme schemes, repetition
- Audio: genre, tempo, mood, energy
- Trends: comparison with current music trends
- Feedback: commercial viability, target audience, improvements
- Reception: predicted perception and market positioning
"""

import re
import json
import sys
from collections import Counter
from typing import Dict, List, Any, Tuple


class SongAnalyzer:
    """Comprehensive song analyzer for audio and lyrics analysis with trend insights"""

    def __init__(self):
        # Music genres and their characteristics
        self.genres = {
            'pop': ['catchy', 'chorus', 'upbeat', 'mainstream', 'radio', 'dance'],
            'rock': ['guitar', 'drums', 'electric', 'band', 'heavy', 'loud'],
            'hip-hop': ['rap', 'beat', 'rhyme', 'flow', 'bars', 'trap', 'bass'],
            'r&b': ['soul', 'smooth', 'groove', 'vocals', 'melody', 'soulful'],
            'country': ['guitar', 'rural', 'southern', 'twang', 'story', 'acoustic'],
            'electronic': ['synth', 'edm', 'drop', 'electronic', 'digital', 'techno'],
            'indie': ['alternative', 'unique', 'artistic', 'experimental', 'raw'],
            'folk': ['acoustic', 'storytelling', 'traditional', 'simple', 'organic'],
        }

        # Lyrical themes
        self.themes = {
            'love': ['love', 'heart', 'kiss', 'romance', 'together', 'forever', 'baby', 'darling'],
            'heartbreak': ['goodbye', 'tears', 'hurt', 'pain', 'lonely', 'miss', 'broken', 'leaving'],
            'party': ['party', 'dance', 'night', 'club', 'drink', 'celebrate', 'fun', 'wild'],
            'empowerment': ['strong', 'power', 'rise', 'fight', 'believe', 'confidence', 'independent'],
            'nostalgia': ['remember', 'memories', 'past', 'yesterday', 'back then', 'used to', 'old days'],
            'social_issues': ['change', 'world', 'justice', 'freedom', 'struggle', 'fight', 'society'],
            'money': ['money', 'rich', 'cash', 'paid', 'wealth', 'expensive', 'luxury', 'stack'],
            'success': ['win', 'top', 'champion', 'victory', 'succeed', 'achieve', 'made it'],
            'spirituality': ['god', 'heaven', 'pray', 'faith', 'soul', 'spirit', 'blessed'],
            'rebellion': ['rebel', 'rules', 'break', 'free', 'wild', 'crazy', 'careless'],
        }

        # Sentiment indicators
        self.positive_words = [
            'love', 'happy', 'joy', 'beautiful', 'amazing', 'wonderful', 'perfect',
            'dream', 'smile', 'shine', 'bright', 'good', 'great', 'best', 'win'
        ]

        self.negative_words = [
            'hurt', 'pain', 'cry', 'sad', 'lonely', 'dark', 'broken', 'lost',
            'hate', 'anger', 'fear', 'wrong', 'bad', 'worst', 'die', 'dead'
        ]

        # Current music trends (2025/2026)
        self.current_trends = {
            'lyrical_themes': ['mental health', 'authenticity', 'personal growth', 'nostalgia'],
            'popular_genres': ['pop', 'hip-hop', 'r&b', 'electronic'],
            'preferred_length': (150, 240),  # 2.5-4 minutes in seconds
            'repetition_sweet_spot': (0.3, 0.5),  # 30-50% repetition
            'sentiment_balance': 'mixed',  # Mix of positive and negative
            'complexity_level': 'moderate',  # Not too complex, not too simple
            'authenticity_focus': True,
        }

        # Stop words for keyword extraction
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'is', 'was', 'are', 'been', 'be', 'have', 'has', 'had',
            'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might',
            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us',
            'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their', 'this', 'that',
        }

    def analyze_lyrics(self, lyrics: str) -> Dict[str, Any]:
        """Comprehensive lyrics analysis"""
        lyrics_lower = lyrics.lower()
        lines = [line.strip() for line in lyrics.split('\n') if line.strip()]
        words = re.findall(r'\b\w+\b', lyrics_lower)

        return {
            'sentiment': self._analyze_sentiment(lyrics_lower, words),
            'themes': self._identify_themes(lyrics_lower),
            'complexity': self._analyze_complexity(lyrics, words, lines),
            'rhyme_scheme': self._analyze_rhyme_scheme(lines),
            'repetition': self._analyze_repetition(lyrics, lines),
            'structure': self._analyze_song_structure(lyrics),
            'narrative': self._analyze_narrative(lyrics_lower),
            'figurative_language': self._detect_figurative_language(lyrics_lower),
            'syllables': self._count_syllables(words),
            'temporal_analysis': self._analyze_temporal_markers(lyrics_lower),
            'word_count': len(words),
            'unique_words': len(set(words)),
            'line_count': len(lines),
            'vocabulary_richness': len(set(words)) / len(words) if words else 0,
        }

    def _analyze_sentiment(self, lyrics_lower: str, words: List[str]) -> Dict[str, Any]:
        """Analyze emotional sentiment of lyrics"""
        positive_count = sum(1 for word in words if word in self.positive_words)
        negative_count = sum(1 for word in words if word in self.negative_words)
        total_sentiment_words = positive_count + negative_count

        if total_sentiment_words == 0:
            sentiment_label = 'neutral'
            sentiment_score = 0
        else:
            sentiment_score = (positive_count - negative_count) / total_sentiment_words
            if sentiment_score > 0.3:
                sentiment_label = 'positive'
            elif sentiment_score < -0.3:
                sentiment_label = 'negative'
            else:
                sentiment_label = 'mixed'

        return {
            'label': sentiment_label,
            'score': round(sentiment_score, 3),
            'positive_words': positive_count,
            'negative_words': negative_count,
        }

    def _identify_themes(self, lyrics_lower: str) -> Dict[str, int]:
        """Identify major themes in lyrics"""
        theme_counts = {}

        for theme, keywords in self.themes.items():
            count = sum(len(re.findall(r'\b' + re.escape(keyword) + r'\b', lyrics_lower))
                       for keyword in keywords)
            if count > 0:
                theme_counts[theme] = count

        # Sort by frequency
        return dict(sorted(theme_counts.items(), key=lambda x: x[1], reverse=True))

    def _analyze_complexity(self, lyrics: str, words: List[str], lines: List[str]) -> Dict[str, Any]:
        """Analyze language complexity and readability"""
        if not words:
            return {'level': 'none', 'avg_word_length': 0, 'avg_line_length': 0}

        avg_word_length = sum(len(word) for word in words) / len(words)
        avg_line_length = sum(len(line.split()) for line in lines) / len(lines) if lines else 0

        # Complexity scoring
        if avg_word_length < 4 and avg_line_length < 8:
            complexity_level = 'simple'
        elif avg_word_length > 5.5 or avg_line_length > 12:
            complexity_level = 'complex'
        else:
            complexity_level = 'moderate'

        return {
            'level': complexity_level,
            'avg_word_length': round(avg_word_length, 2),
            'avg_line_length': round(avg_line_length, 2),
        }

    def _analyze_rhyme_scheme(self, lines: List[str]) -> Dict[str, Any]:
        """Analyze rhyme patterns"""
        if len(lines) < 2:
            return {'pattern': 'none', 'rhyme_density': 0}

        # Simple rhyme detection: check if last words sound similar (same ending)
        rhyming_lines = 0
        last_words = []

        for line in lines:
            words = line.strip().split()
            if words:
                last_word = re.sub(r'[^\w]', '', words[-1].lower())
                if len(last_word) >= 2:
                    last_words.append(last_word[-2:])  # Last 2 characters

        # Count pairs of rhyming endings
        ending_counts = Counter(last_words)
        for count in ending_counts.values():
            if count > 1:
                rhyming_lines += count

        rhyme_density = rhyming_lines / len(lines) if lines else 0

        if rhyme_density > 0.5:
            pattern = 'high'
        elif rhyme_density > 0.2:
            pattern = 'moderate'
        else:
            pattern = 'low'

        return {
            'pattern': pattern,
            'rhyme_density': round(rhyme_density, 3),
        }

    def _analyze_repetition(self, lyrics: str, lines: List[str]) -> Dict[str, Any]:
        """Analyze repetition patterns (chorus, hooks)"""
        if not lines:
            return {'score': 0, 'repeated_phrases': []}

        # Find repeated lines (potential chorus)
        line_counts = Counter(lines)
        repeated_lines = [(line, count) for line, count in line_counts.items() if count > 1]
        repeated_lines.sort(key=lambda x: x[1], reverse=True)

        # Calculate repetition score
        total_repeated = sum(count for _, count in repeated_lines)
        repetition_score = total_repeated / len(lines) if lines else 0

        return {
            'score': round(repetition_score, 3),
            'repeated_phrases': [{'phrase': line[:50], 'count': count}
                                for line, count in repeated_lines[:5]],
        }

    def _analyze_song_structure(self, lyrics: str) -> Dict[str, Any]:
        """Detect song structure (verse, chorus, bridge, etc.)"""
        sections = []
        current_section = []
        lines = lyrics.split('\n')

        # Common section labels
        section_markers = {
            'verse': r'verse\s*\d*',
            'chorus': r'chorus|hook',
            'bridge': r'bridge',
            'pre-chorus': r'pre-?chorus',
            'intro': r'intro',
            'outro': r'outro|coda',
            'refrain': r'refrain',
        }

        detected_sections = []
        for line in lines:
            line_lower = line.lower().strip()

            # Check for section markers
            section_found = False
            for section_type, pattern in section_markers.items():
                if re.match(pattern, line_lower):
                    detected_sections.append(section_type)
                    section_found = True
                    break

        # Count section types
        section_counts = Counter(detected_sections)

        # Determine overall structure
        has_chorus = 'chorus' in section_counts or 'hook' in section_counts
        has_bridge = 'bridge' in section_counts
        verse_count = section_counts.get('verse', 0)

        if has_chorus and has_bridge and verse_count >= 2:
            structure_type = 'standard'  # Verse-Chorus-Bridge
        elif has_chorus and verse_count >= 2:
            structure_type = 'verse-chorus'
        elif verse_count >= 3 and not has_chorus:
            structure_type = 'strophic'  # All verses, no chorus
        else:
            structure_type = 'custom'

        return {
            'type': structure_type,
            'sections_detected': dict(section_counts),
            'has_chorus': has_chorus,
            'has_bridge': has_bridge,
            'verse_count': verse_count,
        }

    def _analyze_narrative(self, lyrics_lower: str) -> Dict[str, Any]:
        """Analyze narrative perspective and tense"""
        # Perspective analysis
        first_person = len(re.findall(r'\b(i|me|my|mine|we|us|our|ours)\b', lyrics_lower))
        second_person = len(re.findall(r'\b(you|your|yours)\b', lyrics_lower))
        third_person = len(re.findall(r'\b(he|she|it|they|them|their|his|her)\b', lyrics_lower))

        total_pronouns = first_person + second_person + third_person

        if total_pronouns == 0:
            perspective = 'unknown'
        else:
            max_count = max(first_person, second_person, third_person)
            if max_count == first_person:
                perspective = 'first-person'
            elif max_count == second_person:
                perspective = 'second-person'
            else:
                perspective = 'third-person'

        # Tense analysis
        past_markers = len(re.findall(r'\b(was|were|had|did|went|came|saw|felt|loved)\b', lyrics_lower))
        present_markers = len(re.findall(r'\b(am|is|are|do|does|go|come|see|feel|love)\b', lyrics_lower))
        future_markers = len(re.findall(r'\b(will|gonna|going to|shall|would)\b', lyrics_lower))

        total_tense = past_markers + present_markers + future_markers

        if total_tense == 0:
            tense = 'unknown'
        else:
            max_tense = max(past_markers, present_markers, future_markers)
            if max_tense == past_markers:
                tense = 'past'
            elif max_tense == present_markers:
                tense = 'present'
            else:
                tense = 'future'

        return {
            'perspective': perspective,
            'tense': tense,
            'pronoun_counts': {
                'first_person': first_person,
                'second_person': second_person,
                'third_person': third_person,
            },
        }

    def _detect_figurative_language(self, lyrics_lower: str) -> Dict[str, Any]:
        """Detect metaphors, similes, and figurative language"""
        # Simile detection (like/as comparisons)
        similes = len(re.findall(r'\b(like|as)\s+\w+\s+(as|like)\b', lyrics_lower))
        similes += len(re.findall(r'\b(like a|like an|like the)\b', lyrics_lower))

        # Metaphor indicators (being/becoming something else)
        metaphors = len(re.findall(r'\b(i am|you are|we are|i\'m|you\'re)\s+\w+', lyrics_lower))

        # Personification indicators
        personification = len(re.findall(r'\b(the \w+ (dances|sings|cries|laughs|speaks|whispers))\b', lyrics_lower))

        # Hyperbole indicators
        hyperbole = len(re.findall(r'\b(always|never|forever|eternity|million|thousand|endless)\b', lyrics_lower))

        # Imagery (sensory words)
        imagery_words = [
            'see', 'look', 'watch', 'color', 'bright', 'dark',  # Visual
            'hear', 'sound', 'whisper', 'loud', 'quiet',  # Auditory
            'touch', 'feel', 'soft', 'hard', 'cold', 'warm',  # Tactile
            'taste', 'sweet', 'bitter',  # Gustatory
            'smell', 'fragrance',  # Olfactory
        ]
        imagery_count = sum(len(re.findall(r'\b' + word + r'\b', lyrics_lower)) for word in imagery_words)

        total_figurative = similes + metaphors + personification + hyperbole
        figurative_density = 'high' if total_figurative > 10 else 'moderate' if total_figurative > 5 else 'low'

        return {
            'similes': similes,
            'metaphors': metaphors,
            'personification': personification,
            'hyperbole': hyperbole,
            'imagery_count': imagery_count,
            'figurative_density': figurative_density,
        }

    def _count_syllables(self, words: List[str]) -> Dict[str, Any]:
        """Estimate syllable count (simple approximation)"""
        def count_word_syllables(word):
            word = word.lower()
            count = 0
            vowels = 'aeiouy'
            previous_was_vowel = False

            for char in word:
                is_vowel = char in vowels
                if is_vowel and not previous_was_vowel:
                    count += 1
                previous_was_vowel = is_vowel

            # Adjust for silent e
            if word.endswith('e'):
                count -= 1

            # Minimum one syllable
            if count == 0:
                count = 1

            return count

        if not words:
            return {'total_syllables': 0, 'avg_syllables_per_word': 0}

        total_syllables = sum(count_word_syllables(word) for word in words)
        avg_syllables = total_syllables / len(words)

        return {
            'total_syllables': total_syllables,
            'avg_syllables_per_word': round(avg_syllables, 2),
        }

    def _analyze_temporal_markers(self, lyrics_lower: str) -> Dict[str, Any]:
        """Analyze temporal references (past, present, future)"""
        past_words = ['yesterday', 'ago', 'before', 'used to', 'remember', 'memories', 'back then', 'once']
        present_words = ['now', 'today', 'tonight', 'right now', 'currently', 'at this moment']
        future_words = ['tomorrow', 'someday', 'future', 'will', 'gonna', 'next', 'soon', 'eventually']

        past_count = sum(len(re.findall(r'\b' + re.escape(word) + r'\b', lyrics_lower)) for word in past_words)
        present_count = sum(len(re.findall(r'\b' + re.escape(word) + r'\b', lyrics_lower)) for word in present_words)
        future_count = sum(len(re.findall(r'\b' + re.escape(word) + r'\b', lyrics_lower)) for word in future_words)

        total = past_count + present_count + future_count

        if total == 0:
            temporal_focus = 'timeless'
        else:
            max_count = max(past_count, present_count, future_count)
            if max_count == past_count:
                temporal_focus = 'past-oriented'
            elif max_count == present_count:
                temporal_focus = 'present-oriented'
            else:
                temporal_focus = 'future-oriented'

        return {
            'focus': temporal_focus,
            'past_references': past_count,
            'present_references': present_count,
            'future_references': future_count,
        }

    def analyze_audio_metadata(self, audio_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze audio characteristics from metadata"""
        # This can be extended with actual audio analysis libraries
        # For now, accepts metadata input

        genre = audio_info.get('genre', 'unknown')
        tempo = audio_info.get('tempo', 120)  # BPM
        duration = audio_info.get('duration', 180)  # seconds
        key = audio_info.get('key', 'unknown')

        # Determine energy level based on tempo
        if tempo < 90:
            energy = 'low'
            mood = 'calm'
        elif tempo < 120:
            energy = 'moderate'
            mood = 'balanced'
        else:
            energy = 'high'
            mood = 'energetic'

        return {
            'genre': genre,
            'tempo': tempo,
            'duration': duration,
            'duration_formatted': self._format_duration(duration),
            'key': key,
            'energy_level': energy,
            'mood': mood,
        }

    def _format_duration(self, seconds: int) -> str:
        """Format duration in MM:SS"""
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes}:{secs:02d}"

    def analyze_trends(self, lyrics_analysis: Dict[str, Any],
                      audio_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Compare song against current music trends"""
        trends = self.current_trends
        alignment_score = 0
        max_score = 0
        insights = []

        # Check genre popularity
        max_score += 1
        if audio_analysis.get('genre', '').lower() in trends['popular_genres']:
            alignment_score += 1
            insights.append(f"✓ Genre ({audio_analysis['genre']}) is currently trending")
        else:
            insights.append(f"○ Genre ({audio_analysis['genre']}) is less mainstream currently")

        # Check duration
        max_score += 1
        duration = audio_analysis.get('duration', 180)
        if trends['preferred_length'][0] <= duration <= trends['preferred_length'][1]:
            alignment_score += 1
            insights.append(f"✓ Duration ({audio_analysis.get('duration_formatted')}) is optimal")
        else:
            if duration < trends['preferred_length'][0]:
                insights.append(f"○ Song is short - consider extending to 2.5-4 minutes")
            else:
                insights.append(f"○ Song is long - consider tightening to 2.5-4 minutes")

        # Check repetition
        max_score += 1
        repetition = lyrics_analysis.get('repetition', {}).get('score', 0)
        if trends['repetition_sweet_spot'][0] <= repetition <= trends['repetition_sweet_spot'][1]:
            alignment_score += 1
            insights.append(f"✓ Repetition level ({repetition:.1%}) is in sweet spot")
        else:
            if repetition < trends['repetition_sweet_spot'][0]:
                insights.append(f"○ Add more repetition/hooks for catchiness")
            else:
                insights.append(f"○ Reduce repetition to avoid monotony")

        # Check sentiment balance
        max_score += 1
        sentiment = lyrics_analysis.get('sentiment', {}).get('label', 'neutral')
        if sentiment == trends['sentiment_balance']:
            alignment_score += 1
            insights.append(f"✓ Emotional balance (mixed sentiment) is on-trend")
        else:
            insights.append(f"○ Consider adding emotional complexity")

        # Check complexity
        max_score += 1
        complexity = lyrics_analysis.get('complexity', {}).get('level', 'moderate')
        if complexity == trends['complexity_level']:
            alignment_score += 1
            insights.append(f"✓ Lyrical complexity is appropriate")
        else:
            if complexity == 'simple':
                insights.append(f"○ Consider adding more lyrical depth")
            else:
                insights.append(f"○ Simplify lyrics for broader appeal")

        trend_alignment = (alignment_score / max_score) * 100 if max_score > 0 else 0

        return {
            'trend_alignment_score': round(trend_alignment, 1),
            'alignment_level': self._get_alignment_level(trend_alignment),
            'insights': insights,
            'current_trends': trends['lyrical_themes'],
        }

    def _get_alignment_level(self, score: float) -> str:
        """Get alignment level label"""
        if score >= 80:
            return 'high'
        elif score >= 50:
            return 'moderate'
        else:
            return 'low'

    def generate_feedback(self, lyrics_analysis: Dict[str, Any],
                         audio_analysis: Dict[str, Any],
                         trends_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive feedback and suggestions"""

        # Calculate commercial viability score
        viability_factors = []
        viability_score = 0
        max_viability = 0

        # Genre factor
        max_viability += 20
        if audio_analysis.get('genre', '').lower() in self.current_trends['popular_genres']:
            viability_score += 20
            viability_factors.append("Popular genre (+20)")
        else:
            viability_score += 10
            viability_factors.append("Niche genre (+10)")

        # Trend alignment factor
        max_viability += 30
        trend_score = trends_analysis.get('trend_alignment_score', 0)
        viability_score += (trend_score / 100) * 30
        viability_factors.append(f"Trend alignment (+{round((trend_score / 100) * 30)})")

        # Lyrics quality factor
        max_viability += 25
        vocab_richness = lyrics_analysis.get('vocabulary_richness', 0)
        if vocab_richness > 0.5:
            viability_score += 25
            viability_factors.append("Strong vocabulary (+25)")
        elif vocab_richness > 0.3:
            viability_score += 15
            viability_factors.append("Good vocabulary (+15)")
        else:
            viability_score += 8
            viability_factors.append("Limited vocabulary (+8)")

        # Repetition/catchiness factor
        max_viability += 15
        repetition = lyrics_analysis.get('repetition', {}).get('score', 0)
        if 0.3 <= repetition <= 0.5:
            viability_score += 15
            viability_factors.append("Optimal catchiness (+15)")
        elif 0.2 <= repetition <= 0.6:
            viability_score += 10
            viability_factors.append("Good catchiness (+10)")
        else:
            viability_score += 5
            viability_factors.append("Needs work on hooks (+5)")

        # Sentiment factor
        max_viability += 10
        sentiment = lyrics_analysis.get('sentiment', {}).get('label', 'neutral')
        if sentiment in ['mixed', 'positive']:
            viability_score += 10
            viability_factors.append("Appealing sentiment (+10)")
        else:
            viability_score += 5
            viability_factors.append("Consider emotional balance (+5)")

        commercial_viability = (viability_score / max_viability) * 100

        # Identify target audience
        target_audience = self._identify_target_audience(lyrics_analysis, audio_analysis)

        # Generate strengths
        strengths = self._identify_strengths(lyrics_analysis, audio_analysis, trends_analysis)

        # Generate areas for improvement
        improvements = self._suggest_improvements(lyrics_analysis, audio_analysis, trends_analysis)

        return {
            'commercial_viability': {
                'score': round(commercial_viability, 1),
                'rating': self._get_viability_rating(commercial_viability),
                'factors': viability_factors,
            },
            'target_audience': target_audience,
            'strengths': strengths,
            'areas_for_improvement': improvements,
        }

    def _get_viability_rating(self, score: float) -> str:
        """Get viability rating label"""
        if score >= 80:
            return 'excellent'
        elif score >= 65:
            return 'good'
        elif score >= 50:
            return 'moderate'
        else:
            return 'needs_improvement'

    def _identify_target_audience(self, lyrics_analysis: Dict[str, Any],
                                  audio_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Identify likely target audience"""
        themes = lyrics_analysis.get('themes', {})
        genre = audio_analysis.get('genre', 'unknown').lower()
        energy = audio_analysis.get('energy_level', 'moderate')

        # Age demographic
        if 'party' in themes or 'money' in themes or energy == 'high':
            age_group = '16-28 (Gen Z / Young Millennials)'
        elif 'nostalgia' in themes or 'heartbreak' in themes:
            age_group = '25-40 (Millennials)'
        elif 'social_issues' in themes or 'spirituality' in themes:
            age_group = '30-50 (Older Millennials / Gen X)'
        else:
            age_group = '18-35 (Young Adults)'

        # Lifestyle preferences
        if genre in ['pop', 'electronic']:
            lifestyle = ['Mainstream listeners', 'Radio audience', 'Streaming playlists']
        elif genre in ['indie', 'folk']:
            lifestyle = ['Alternative music fans', 'Coffee shop culture', 'Festival-goers']
        elif genre in ['hip-hop', 'r&b']:
            lifestyle = ['Urban culture', 'Hip-hop community', 'Streetwear enthusiasts']
        else:
            lifestyle = ['Genre-specific fans', 'Music enthusiasts']

        return {
            'primary_age_group': age_group,
            'lifestyle_preferences': lifestyle,
            'listening_context': self._get_listening_context(audio_analysis),
        }

    def _get_listening_context(self, audio_analysis: Dict[str, Any]) -> List[str]:
        """Determine ideal listening contexts"""
        energy = audio_analysis.get('energy_level', 'moderate')
        mood = audio_analysis.get('mood', 'balanced')

        contexts = []

        if energy == 'high':
            contexts.extend(['Workout playlists', 'Party/club', 'Road trips'])
        elif energy == 'low':
            contexts.extend(['Study sessions', 'Relaxation', 'Evening wind-down'])
        else:
            contexts.extend(['Casual listening', 'Daily commute', 'Background music'])

        return contexts

    def _identify_strengths(self, lyrics_analysis: Dict[str, Any],
                           audio_analysis: Dict[str, Any],
                           trends_analysis: Dict[str, Any]) -> List[str]:
        """Identify song strengths"""
        strengths = []

        # Vocabulary
        vocab_richness = lyrics_analysis.get('vocabulary_richness', 0)
        if vocab_richness > 0.5:
            strengths.append("Rich and diverse vocabulary")

        # Themes
        themes = lyrics_analysis.get('themes', {})
        if themes:
            top_theme = list(themes.keys())[0]
            strengths.append(f"Clear thematic focus on {top_theme}")

        # Repetition
        repetition = lyrics_analysis.get('repetition', {}).get('score', 0)
        if 0.3 <= repetition <= 0.5:
            strengths.append("Well-balanced repetition and hooks")

        # Rhyme scheme
        rhyme_pattern = lyrics_analysis.get('rhyme_scheme', {}).get('pattern', 'low')
        if rhyme_pattern in ['high', 'moderate']:
            strengths.append("Strong rhyme structure")

        # Sentiment
        sentiment = lyrics_analysis.get('sentiment', {}).get('label', 'neutral')
        if sentiment == 'mixed':
            strengths.append("Emotional depth with mixed sentiment")
        elif sentiment == 'positive':
            strengths.append("Uplifting and positive energy")

        # Trend alignment
        trend_score = trends_analysis.get('trend_alignment_score', 0)
        if trend_score >= 70:
            strengths.append("Strong alignment with current trends")

        if not strengths:
            strengths.append("Unique and distinctive approach")

        return strengths

    def _suggest_improvements(self, lyrics_analysis: Dict[str, Any],
                             audio_analysis: Dict[str, Any],
                             trends_analysis: Dict[str, Any]) -> List[str]:
        """Suggest areas for improvement"""
        improvements = []

        # Vocabulary
        vocab_richness = lyrics_analysis.get('vocabulary_richness', 0)
        if vocab_richness < 0.3:
            improvements.append("Expand vocabulary - use more diverse word choices")

        # Complexity
        complexity = lyrics_analysis.get('complexity', {}).get('level', 'moderate')
        if complexity == 'simple':
            improvements.append("Add more lyrical depth and metaphorical language")
        elif complexity == 'complex':
            improvements.append("Simplify language for broader accessibility")

        # Repetition
        repetition = lyrics_analysis.get('repetition', {}).get('score', 0)
        if repetition < 0.2:
            improvements.append("Add a memorable chorus or hook for catchiness")
        elif repetition > 0.6:
            improvements.append("Reduce repetition to maintain listener interest")

        # Rhyme
        rhyme_pattern = lyrics_analysis.get('rhyme_scheme', {}).get('pattern', 'low')
        if rhyme_pattern == 'low':
            improvements.append("Strengthen rhyme scheme for better flow")

        # Duration
        duration = audio_analysis.get('duration', 180)
        if duration < 150:
            improvements.append("Consider extending song length (aim for 2.5-4 minutes)")
        elif duration > 240:
            improvements.append("Consider tightening structure (aim for 2.5-4 minutes)")

        # Trend alignment
        trend_score = trends_analysis.get('trend_alignment_score', 0)
        if trend_score < 50:
            improvements.append("Research current trends for better market positioning")

        if not improvements:
            improvements.append("Song is well-balanced - focus on production quality")

        return improvements

    def predict_reception(self, lyrics_analysis: Dict[str, Any],
                         audio_analysis: Dict[str, Any],
                         feedback: Dict[str, Any]) -> Dict[str, Any]:
        """Predict how the song will be received"""

        viability_score = feedback['commercial_viability']['score']
        themes = lyrics_analysis.get('themes', {})
        sentiment = lyrics_analysis.get('sentiment', {}).get('label', 'neutral')

        # Overall reception prediction
        if viability_score >= 75:
            overall_reception = 'strong'
            description = "High commercial potential with broad appeal"
        elif viability_score >= 60:
            overall_reception = 'positive'
            description = "Good reception expected within target demographic"
        elif viability_score >= 45:
            overall_reception = 'moderate'
            description = "Mixed reception - may appeal to niche audience"
        else:
            overall_reception = 'limited'
            description = "Limited mainstream appeal - needs refinement"

        # Platform predictions
        platform_fit = {}

        # Streaming platforms
        if viability_score >= 60:
            platform_fit['spotify_playlists'] = 'high'
            platform_fit['apple_music'] = 'high'
        else:
            platform_fit['spotify_playlists'] = 'moderate'
            platform_fit['apple_music'] = 'moderate'

        # Radio
        genre = audio_analysis.get('genre', 'unknown').lower()
        if genre in ['pop', 'hip-hop', 'r&b'] and viability_score >= 65:
            platform_fit['radio_airplay'] = 'good'
        else:
            platform_fit['radio_airplay'] = 'limited'

        # Social media
        if 'party' in themes or 'empowerment' in themes:
            platform_fit['tiktok_viral_potential'] = 'high'
        else:
            platform_fit['tiktok_viral_potential'] = 'moderate'

        # Critical reception
        complexity = lyrics_analysis.get('complexity', {}).get('level', 'moderate')
        vocab_richness = lyrics_analysis.get('vocabulary_richness', 0)

        if complexity in ['moderate', 'complex'] and vocab_richness > 0.4:
            critical_reception = 'favorable'
        else:
            critical_reception = 'mixed'

        # Market positioning
        if viability_score >= 70:
            positioning = 'Mainstream ready - commercial single potential'
        elif viability_score >= 55:
            positioning = 'Album track or genre-focused release'
        else:
            positioning = 'Indie/underground circuit or needs development'

        return {
            'overall_reception': overall_reception,
            'description': description,
            'platform_fit': platform_fit,
            'critical_reception': critical_reception,
            'market_positioning': positioning,
        }

    def analyze(self, lyrics: str, audio_info: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Complete song analysis pipeline

        Args:
            lyrics: Song lyrics text
            audio_info: Optional dict with audio metadata (genre, tempo, duration, key)

        Returns:
            Complete analysis results
        """
        if audio_info is None:
            audio_info = {
                'genre': 'unknown',
                'tempo': 120,
                'duration': 180,
                'key': 'unknown',
            }

        # Perform all analyses
        lyrics_analysis = self.analyze_lyrics(lyrics)
        audio_analysis = self.analyze_audio_metadata(audio_info)
        trends_analysis = self.analyze_trends(lyrics_analysis, audio_analysis)
        feedback = self.generate_feedback(lyrics_analysis, audio_analysis, trends_analysis)
        reception = self.predict_reception(lyrics_analysis, audio_analysis, feedback)

        return {
            'lyrics_analysis': lyrics_analysis,
            'audio_analysis': audio_analysis,
            'trends_analysis': trends_analysis,
            'feedback': feedback,
            'predicted_reception': reception,
        }

    def export_results(self, results: Dict[str, Any], output_file: str):
        """Export analysis results to JSON file"""
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"Results exported to: {output_file}")


def main():
    """CLI interface for song analyzer"""
    if len(sys.argv) < 2:
        print("Usage: python3 song_analyzer.py <lyrics_file> [--audio-info genre:tempo:duration:key] [--export output.json]")
        print("\nExample:")
        print("  python3 song_analyzer.py song.txt")
        print("  python3 song_analyzer.py song.txt --audio-info pop:128:195:C")
        print("  python3 song_analyzer.py song.txt --export results.json")
        sys.exit(1)

    lyrics_file = sys.argv[1]

    # Parse audio info if provided
    audio_info = {'genre': 'pop', 'tempo': 120, 'duration': 180, 'key': 'C'}
    if '--audio-info' in sys.argv:
        info_idx = sys.argv.index('--audio-info') + 1
        if info_idx < len(sys.argv):
            parts = sys.argv[info_idx].split(':')
            if len(parts) >= 4:
                audio_info = {
                    'genre': parts[0],
                    'tempo': int(parts[1]),
                    'duration': int(parts[2]),
                    'key': parts[3],
                }

    # Read lyrics
    try:
        with open(lyrics_file, 'r', encoding='utf-8') as f:
            lyrics = f.read()
    except FileNotFoundError:
        print(f"Error: File '{lyrics_file}' not found")
        sys.exit(1)

    # Analyze
    analyzer = SongAnalyzer()
    results = analyzer.analyze(lyrics, audio_info)

    # Export if requested
    if '--export' in sys.argv:
        export_idx = sys.argv.index('--export') + 1
        if export_idx < len(sys.argv):
            analyzer.export_results(results, sys.argv[export_idx])
    else:
        # Print results
        print("\n" + "="*80)
        print("SONG ANALYSIS RESULTS")
        print("="*80)

        print("\n📝 LYRICS ANALYSIS")
        print("-" * 80)
        la = results['lyrics_analysis']
        print(f"Word Count: {la['word_count']}")
        print(f"Unique Words: {la['unique_words']}")
        print(f"Vocabulary Richness: {la['vocabulary_richness']:.2%}")
        print(f"\nSentiment: {la['sentiment']['label'].upper()} (score: {la['sentiment']['score']})")
        print(f"Complexity: {la['complexity']['level'].upper()}")
        print(f"Rhyme Pattern: {la['rhyme_scheme']['pattern'].upper()}")
        print(f"Repetition Score: {la['repetition']['score']:.1%}")

        if la['themes']:
            print(f"\nTop Themes:")
            for theme, count in list(la['themes'].items())[:5]:
                print(f"  - {theme.replace('_', ' ').title()}: {count} mentions")

        # New analysis sections
        print(f"\n📖 Narrative & Structure:")
        narrative = la.get('narrative', {})
        print(f"  Perspective: {narrative.get('perspective', 'unknown').title()}")
        print(f"  Tense: {narrative.get('tense', 'unknown').title()}")

        temporal = la.get('temporal_analysis', {})
        print(f"  Temporal Focus: {temporal.get('focus', 'unknown').title()}")

        structure = la.get('structure', {})
        print(f"  Song Structure: {structure.get('type', 'custom').title()}")
        if structure.get('sections_detected'):
            sections_str = ', '.join([f"{k.title()} ({v})" for k, v in structure['sections_detected'].items()])
            print(f"  Sections: {sections_str}")

        print(f"\n🎨 Figurative Language:")
        fig_lang = la.get('figurative_language', {})
        print(f"  Density: {fig_lang.get('figurative_density', 'low').upper()}")
        print(f"  Similes: {fig_lang.get('similes', 0)} | Metaphors: {fig_lang.get('metaphors', 0)}")
        print(f"  Imagery: {fig_lang.get('imagery_count', 0)} sensory words")

        syllables = la.get('syllables', {})
        print(f"\n📊 Metrics:")
        print(f"  Total Syllables: {syllables.get('total_syllables', 0)}")
        print(f"  Avg Syllables/Word: {syllables.get('avg_syllables_per_word', 0)}")

        print("\n🎵 AUDIO ANALYSIS")
        print("-" * 80)
        aa = results['audio_analysis']
        print(f"Genre: {aa['genre']}")
        print(f"Tempo: {aa['tempo']} BPM")
        print(f"Duration: {aa['duration_formatted']}")
        print(f"Energy Level: {aa['energy_level']}")
        print(f"Mood: {aa['mood']}")

        print("\n📊 TRENDS ANALYSIS")
        print("-" * 80)
        ta = results['trends_analysis']
        print(f"Trend Alignment: {ta['trend_alignment_score']}% ({ta['alignment_level'].upper()})")
        print(f"\nInsights:")
        for insight in ta['insights']:
            print(f"  {insight}")

        print("\n💡 FEEDBACK")
        print("-" * 80)
        fb = results['feedback']
        viability = fb['commercial_viability']
        print(f"Commercial Viability: {viability['score']}% ({viability['rating'].upper()})")

        print(f"\n✨ Strengths:")
        for strength in fb['strengths']:
            print(f"  • {strength}")

        print(f"\n🔧 Areas for Improvement:")
        for improvement in fb['areas_for_improvement']:
            print(f"  • {improvement}")

        print(f"\n🎯 Target Audience:")
        ta = fb['target_audience']
        print(f"  Primary Age: {ta['primary_age_group']}")
        print(f"  Lifestyle: {', '.join(ta['lifestyle_preferences'])}")
        print(f"  Context: {', '.join(ta['listening_context'])}")

        print("\n🌟 PREDICTED RECEPTION")
        print("-" * 80)
        pr = results['predicted_reception']
        print(f"Overall: {pr['overall_reception'].upper()}")
        print(f"Description: {pr['description']}")
        print(f"Market Position: {pr['market_positioning']}")
        print(f"\nPlatform Fit:")
        for platform, fit in pr['platform_fit'].items():
            print(f"  - {platform.replace('_', ' ').title()}: {fit.upper()}")

        print("\n" + "="*80)


if __name__ == "__main__":
    main()
