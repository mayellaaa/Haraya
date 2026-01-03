"""
Text preprocessing and normalization for HARAYA system.
Handles tokenization, standardization, and mapping variations to canonical forms.
"""

import re
from typing import List, Dict

class TextPreprocessor:
    """Preprocesses input text for DFA pattern matching."""
    
    def __init__(self, db_manager=None):
        self.db_manager = db_manager
        self.slang_map = self._initialize_slang_map()
        
    def _initialize_slang_map(self):
        """Initialize common slang and abbreviation mappings."""
        return {
            # Common Filipino/Tagalog variations
            'pahipo': 'hawakan',
            'hawak': 'hawakan',
            'hipo': 'hawakan',
            'dapat hawakan': 'hawakan',
            'hindi mo dapat hawakan': 'unwanted contact',
            
            # Online/texting abbreviations
            'u': 'you',
            'ur': 'your',
            'r': 'are',
            'b': 'be',
            'c': 'see',
            'y': 'why',
            '2': 'to',
            '4': 'for',
            
            # Common harassment-related variations
            'sexy': 'unwanted comment',
            'hot': 'unwanted comment',
            'ganda': 'unwanted comment',
        }
    
    def normalize_text(self, text: str) -> str:
        """Normalize text by converting to lowercase and removing extra spaces."""
        text = text.lower().strip()
        text = re.sub(r'\s+', ' ', text)
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words."""
        normalized = self.normalize_text(text)
        tokens = re.findall(r'\b\w+\b', normalized)
        return tokens
    
    def replace_slang(self, tokens: List[str]) -> List[str]:
        """Replace slang and abbreviations with canonical forms."""
        result = []
        for token in tokens:
            if token in self.slang_map:
                result.append(self.slang_map[token])
            else:
                result.append(token)
        return result
    
    def detect_phrases(self, text: str) -> List[str]:
        """Detect multi-word phrases in text."""
        normalized = self.normalize_text(text)
        phrases = []
        
        # Common harassment phrases (can be expanded)
        common_phrases = [
            'hindi mo dapat',
            'unwanted contact',
            'don\'t touch',
            'wag mong hawakan',
            'hindi ko gusto',
            'stop it',
            'leave me alone',
            'i feel uncomfortable',
            'ayaw ko',
        ]
        
        for phrase in common_phrases:
            if phrase in normalized:
                phrases.append(phrase)
        
        return phrases
    
    def preprocess(self, text: str) -> Dict[str, List[str]]:
        """
        Main preprocessing function.
        Returns a dictionary with tokens, phrases, and normalized text.
        """
        normalized = self.normalize_text(text)
        tokens = self.tokenize(normalized)
        tokens = self.replace_slang(tokens)
        phrases = self.detect_phrases(normalized)
        
        return {
            'original': text,
            'normalized': normalized,
            'tokens': tokens,
            'phrases': phrases,
            'all_symbols': tokens + phrases  # Combined for DFA processing
        }


