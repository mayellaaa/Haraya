"""
DFA-based pattern matching engine for HARAYA system.
Implements a deterministic finite automaton for harassment pattern detection.
"""

from typing import Dict, Set, List, Tuple, Optional
from collections import defaultdict

class DFAState:
    """Represents a state in the DFA."""
    
    def __init__(self, state_id: int, is_accepting: bool = False, severity: str = 'low'):
        self.state_id = state_id
        self.is_accepting = is_accepting
        self.severity = severity  # 'low', 'medium', 'high'
        self.transitions = {}  # symbol -> next_state_id
        self.description = ""
        self.full_pattern = ""  # Store the full pattern that leads to this state
    
    def add_transition(self, symbol: str, next_state_id: int):
        """Add a transition from this state on a given symbol."""
        self.transitions[symbol] = next_state_id

class HarassmentDFA:
    """
    Deterministic Finite Automaton for detecting harassment patterns.
    Uses a trie-like structure to efficiently match multiple patterns.
    """
    
    def __init__(self, db_manager=None):
        self.db_manager = db_manager
        self.states = {}  # state_id -> DFAState
        self.initial_state_id = 0
        self.current_state_id = 0
        self._build_dfa()
    
    def _create_state(self, is_accepting: bool = False, severity: str = 'low') -> int:
        """Create a new state and return its ID."""
        state_id = self.current_state_id
        self.current_state_id += 1
        self.states[state_id] = DFAState(state_id, is_accepting, severity)
        return state_id
    
    def _build_dfa(self):
        """Build the DFA from the pattern database."""
        # Create initial state
        self.initial_state_id = self._create_state(is_accepting=False, severity='low')
        
        if self.db_manager:
            patterns = self.db_manager.get_all_patterns()
            for pattern in patterns:
                self._add_pattern_to_dfa(pattern)
        else:
            # Use default patterns if no database
            self._add_default_patterns()
    
    def _add_pattern_to_dfa(self, pattern_obj):
        """Add a pattern from the database to the DFA."""
        pattern = pattern_obj.pattern.lower()
        tokens = pattern.split()
        severity = pattern_obj.severity
        
        current_state = self.initial_state_id
        
        # Navigate through existing states, creating new ones as needed
        for i, token in enumerate(tokens):
            is_last = (i == len(tokens) - 1)
            
            # Check if transition exists
            if token in self.states[current_state].transitions:
                next_state_id = self.states[current_state].transitions[token]
                current_state = next_state_id
            else:
                # Create new state
                if is_last:
                    next_state_id = self._create_state(
                        is_accepting=True,
                        severity=severity
                    )
                    self.states[next_state_id].description = pattern_obj.description or pattern
                    self.states[next_state_id].full_pattern = pattern
                else:
                    next_state_id = self._create_state(
                        is_accepting=False,
                        severity='low'
                    )
                
                # Add transition
                self.states[current_state].add_transition(token, next_state_id)
                current_state = next_state_id
    
    def _add_default_patterns(self):
        """Add default harassment patterns if database is not available."""
        default_patterns = [
            ('unwanted comment', 'medium', 'verbal'),
            ('hawakan', 'high', 'physical'),
            ('unwanted contact', 'high', 'physical'),
            ('hindi mo dapat', 'medium', 'verbal'),
            ('uncomfortable', 'low', 'verbal'),
            ('threat', 'high', 'threat'),
            ('stop it', 'medium', 'verbal'),
            ('leave me alone', 'medium', 'verbal'),
            ('hindi ko gusto', 'medium', 'verbal'),
        ]
        
        # Convert to pattern objects for compatibility
        from types import SimpleNamespace
        for pattern, severity, category in default_patterns:
            pattern_obj = SimpleNamespace(
                pattern=pattern,
                severity=severity,
                category=category,
                description=f"Pattern: {pattern}"
            )
            self._add_pattern_to_dfa(pattern_obj)
    
    def process_input(self, tokens: List[str]) -> Dict:
        """
        Process input tokens through the DFA.
        Returns a dictionary with detection results.
        """
        current_state = self.initial_state_id
        detected_patterns = []
        max_severity = 'low'
        
        for token in tokens:
            if token in self.states[current_state].transitions:
                next_state_id = self.states[current_state].transitions[token]
                current_state = next_state_id
                
                # Check if we reached an accepting state
                if self.states[current_state].is_accepting:
                    severity = self.states[current_state].severity
                    full_pattern = self.states[current_state].full_pattern or token
                    detected_patterns.append({
                        'pattern': full_pattern,
                        'severity': severity,
                        'description': self.states[current_state].description
                    })
                    
                    # Update max severity
                    severity_levels = {'low': 1, 'medium': 2, 'high': 3}
                    if severity_levels[severity] > severity_levels[max_severity]:
                        max_severity = severity
                    
                    # Reset to initial state to detect multiple patterns
                    current_state = self.initial_state_id
            else:
                # No transition found, reset to initial state
                current_state = self.initial_state_id
        
        return {
            'detected': len(detected_patterns) > 0,
            'patterns': detected_patterns,
            'severity': max_severity,
            'final_state': current_state
        }
    
    def reset(self):
        """Reset the DFA to initial state."""
        current_state = self.initial_state_id

