"""
Initialize the HARAYA database with default harassment patterns.
"""

from database import DatabaseManager

def initialize_database():
    """Populate the database with initial harassment patterns."""
    db = DatabaseManager()
    
    print("Initializing HARAYA database...")
    
    # High severity patterns (physical harassment)
    db.add_pattern(
        pattern='hawakan',
        pattern_type='word',
        severity='high',
        category='physical',
        description='Unwanted physical contact or touching'
    )
    
    db.add_pattern(
        pattern='unwanted contact',
        pattern_type='phrase',
        severity='high',
        category='physical',
        description='Any form of unwanted physical contact'
    )
    
    db.add_pattern(
        pattern='hipo',
        pattern_type='word',
        severity='high',
        category='physical',
        description='Unwanted touching (Tagalog)'
    )
    
    db.add_pattern(
        pattern='pahipo',
        pattern_type='word',
        severity='high',
        category='physical',
        description='Request for unwanted touching (Tagalog)'
    )
    
    # Medium severity patterns (verbal harassment)
    db.add_pattern(
        pattern='unwanted comment',
        pattern_type='phrase',
        severity='medium',
        category='verbal',
        description='Inappropriate or unwanted verbal comments about appearance or body'
    )
    
    db.add_pattern(
        pattern='hindi mo dapat',
        pattern_type='phrase',
        severity='medium',
        category='verbal',
        description='Expression of something that should not be done (warning sign)'
    )
    
    db.add_pattern(
        pattern='stop it',
        pattern_type='phrase',
        severity='medium',
        category='verbal',
        description='Request to stop inappropriate behavior'
    )
    
    db.add_pattern(
        pattern='leave me alone',
        pattern_type='phrase',
        severity='medium',
        category='verbal',
        description='Request to be left alone, indicating harassment'
    )
    
    db.add_pattern(
        pattern='hindi ko gusto',
        pattern_type='phrase',
        severity='medium',
        category='verbal',
        description='Expression of dislike or discomfort (Tagalog)'
    )
    
    db.add_pattern(
        pattern='ayaw ko',
        pattern_type='phrase',
        severity='medium',
        category='verbal',
        description='Expression of refusal or discomfort (Tagalog)'
    )
    
    # Threat patterns
    db.add_pattern(
        pattern='threat',
        pattern_type='word',
        severity='high',
        category='threat',
        description='Direct or indirect threats'
    )
    
    db.add_pattern(
        pattern='uncomfortable',
        pattern_type='word',
        severity='low',
        category='verbal',
        description='Expression of discomfort'
    )
    
    # Add variants
    patterns = db.get_all_patterns()
    for pattern in patterns:
        if pattern.pattern == 'hawakan':
            db.add_variant('hawak', pattern.id)
            db.add_variant('hipo', pattern.id)
            db.add_variant('pahipo', pattern.id)
    
    print(f"Database initialized with {len(patterns)} patterns.")
    print("HARAYA system ready!")
    
    db.close()

if __name__ == '__main__':
    initialize_database()


