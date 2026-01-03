# DFA Engine: Where Harassment is Determined

This document explains the specific parts of the DFA engine where harassment detection happens.

## Overview

The harassment detection happens in **TWO main stages**:
1. **Pattern Detection** (in `dfa_engine.py`) - DFA finds matching patterns
2. **Classification** (in `response_generator.py`) - Patterns are classified as harassment

---

## Part 1: Pattern Detection in DFA Engine

### Location: `dfa_engine.py` → `process_input()` method (Lines 117-157)

This is where the DFA processes input and detects harassment patterns.

### Key Section: Accepting State Detection (Lines 131-147)

```python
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
```

**What happens here:**
- When the DFA reaches an **accepting state**, it means a harassment pattern was found
- The pattern's severity (low/medium/high) is recorded
- All detected patterns are collected in `detected_patterns` list
- The maximum severity is tracked

### How Accepting States Are Created (Lines 75-81)

```python
if is_last:
    next_state_id = self._create_state(
        is_accepting=True,  # ← THIS marks it as an accepting state
        severity=severity   # ← Severity level is assigned here
    )
    self.states[next_state_id].description = pattern_obj.description or pattern
    self.states[next_state_id].full_pattern = pattern
```

**What happens here:**
- When adding patterns to the DFA, the **final state** of each pattern is marked as `is_accepting=True`
- This means when the DFA follows transitions and reaches this state, the pattern is **detected**
- Each accepting state has a severity level (low, medium, high)

---

## Part 2: Classification as Harassment

### Location: `response_generator.py` → `classify()` method (Lines 18-45)

This is where detected patterns are classified as "safe", "suspicious", or "harassment".

### Key Section: Harassment Classification Logic (Lines 29-35)

```python
# High severity always means harassment
if severity == 'high':
    return 'harassment'

# Medium severity with multiple patterns is harassment
if severity == 'medium' and num_patterns >= 1:
    return 'harassment'
```

**Classification Rules:**
1. **High severity** → Always classified as "harassment"
2. **Medium severity** with 1+ patterns → "harassment"
3. **Low severity** with 2+ patterns → "suspicious"
4. **Low severity** with 1 pattern → "suspicious"
5. **No patterns detected** → "safe"

---

## Complete Flow Example

Let's trace through an example:

**Input:** "He tried to hawakan me"

1. **Preprocessing** → Tokenizes to: `['he', 'tried', 'to', 'hawakan', 'me']`

2. **DFA Processing** (`process_input`):
   - Starts at initial state (state 0)
   - Processes each token through transitions
   - When it sees "hawakan", it follows transitions and reaches an **accepting state**
   - This accepting state has `is_accepting=True` and `severity='high'`
   - Pattern is detected and added to `detected_patterns`

3. **Result from DFA:**
   ```python
   {
       'detected': True,
       'patterns': [{'pattern': 'hawakan', 'severity': 'high', ...}],
       'severity': 'high'
   }
   ```

4. **Classification** (`classify`):
   - Severity is 'high'
   - Returns `'harassment'` immediately (line 30-31)

---

## Key Code Locations Summary

| Action | File | Line Numbers | What It Does |
|--------|------|--------------|--------------|
| **Accepting State Creation** | `dfa_engine.py` | 75-81 | Marks pattern endpoints as accepting states with severity |
| **Pattern Detection** | `dfa_engine.py` | 131-147 | Checks if current state is accepting → detects pattern |
| **Harassment Classification** | `response_generator.py` | 29-35 | Converts detected patterns → "harassment" classification |

---

## How to Modify Detection Logic

### To change when harassment is detected:

**Option 1: Change severity levels in database**
- Edit patterns in `init_db.py` or database
- Change `severity='high'` to `severity='medium'` or vice versa

**Option 2: Change classification rules**
- Edit `response_generator.py` → `classify()` method
- Modify the conditions on lines 29-43

**Option 3: Add new patterns**
- Add to database via `init_db.py` or `DatabaseManager.add_pattern()`
- DFA will automatically include them in detection

---

## Important Concepts

### Accepting States
- States where patterns **complete**
- Marked with `is_accepting=True`
- Store the severity and pattern description
- **When reached = pattern detected**

### Severity Levels
- **High**: Physical harassment, threats → Always harassment
- **Medium**: Verbal harassment → Harassment when detected
- **Low**: Discomfort indicators → Suspicious

### State Transitions
- DFA follows transitions based on input tokens
- Each token moves from one state to next
- If transition doesn't exist, returns to initial state
- If accepting state reached, pattern is detected


