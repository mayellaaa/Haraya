"""
Database models and lexicon management for HARAYA system.
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

Base = declarative_base()

class HarassmentPattern(Base):
    """Model for storing harassment patterns in the lexicon."""
    __tablename__ = 'harassment_patterns'
    
    id = Column(Integer, primary_key=True)
    pattern = Column(String(500), nullable=False, unique=True)
    pattern_type = Column(String(50), nullable=False)  # 'word', 'phrase', 'sequence'
    severity = Column(String(20), nullable=False)  # 'low', 'medium', 'high'
    category = Column(String(50))  # 'verbal', 'physical', 'online', 'threat'
    description = Column(Text)
    
    def __repr__(self):
        return f"<HarassmentPattern(pattern='{self.pattern}', type='{self.pattern_type}', severity='{self.severity}')>"

class PatternVariant(Base):
    """Model for storing variations/synonyms of patterns (slang, abbreviations)."""
    __tablename__ = 'pattern_variants'
    
    id = Column(Integer, primary_key=True)
    variant = Column(String(200), nullable=False)
    canonical_pattern_id = Column(Integer, nullable=False)
    
    def __repr__(self):
        return f"<PatternVariant(variant='{self.variant}')>"

class DatabaseManager:
    """Manages database connections and operations."""
    
    def __init__(self, db_path='haraya.db'):
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}', echo=False)
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def get_all_patterns(self):
        """Retrieve all harassment patterns from the database."""
        return self.session.query(HarassmentPattern).all()
    
    def get_patterns_by_severity(self, severity):
        """Get patterns filtered by severity level."""
        return self.session.query(HarassmentPattern).filter(
            HarassmentPattern.severity == severity
        ).all()
    
    def add_pattern(self, pattern, pattern_type, severity, category=None, description=None):
        """Add a new harassment pattern to the lexicon."""
        existing = self.session.query(HarassmentPattern).filter(
            HarassmentPattern.pattern == pattern
        ).first()
        
        if existing:
            return existing
        
        new_pattern = HarassmentPattern(
            pattern=pattern,
            pattern_type=pattern_type,
            severity=severity,
            category=category,
            description=description
        )
        self.session.add(new_pattern)
        self.session.commit()
        return new_pattern
    
    def add_variant(self, variant, canonical_pattern_id):
        """Add a variant/synonym for a pattern."""
        new_variant = PatternVariant(
            variant=variant,
            canonical_pattern_id=canonical_pattern_id
        )
        self.session.add(new_variant)
        self.session.commit()
        return new_variant
    
    def get_variants(self, pattern_id):
        """Get all variants for a given pattern."""
        return self.session.query(PatternVariant).filter(
            PatternVariant.canonical_pattern_id == pattern_id
        ).all()
    
    def search_pattern(self, text):
        """Search for patterns in the database."""
        return self.session.query(HarassmentPattern).filter(
            HarassmentPattern.pattern.contains(text)
        ).all()
    
    def close(self):
        """Close the database session."""
        self.session.close()


