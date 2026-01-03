"""
Response generation and classification logic for HARAYA system.
Provides recommendations based on detected harassment patterns.
"""

from typing import Dict, List

class ResponseGenerator:
    """Generates appropriate responses and recommendations based on DFA results."""
    
    def __init__(self):
        self.classification_thresholds = {
            'safe': {'min_severity': 'low', 'max_patterns': 0},
            'suspicious': {'min_severity': 'low', 'max_patterns': 2},
            'harassment': {'min_severity': 'medium', 'max_patterns': float('inf')}
        }
    
    def classify(self, dfa_result: Dict) -> str:
        """
        Classify the input based on DFA results.
        Returns: 'safe', 'suspicious', or 'harassment'
        """
        if not dfa_result['detected']:
            return 'safe'
        
        severity = dfa_result['severity']
        num_patterns = len(dfa_result['patterns'])
        
        # High severity always means harassment
        if severity == 'high':
            return 'harassment'
        
        # Medium severity with multiple patterns is harassment
        if severity == 'medium' and num_patterns >= 1:
            return 'harassment'
        
        # Low severity with multiple patterns is suspicious
        if severity == 'low' and num_patterns >= 2:
            return 'suspicious'
        
        # Single low severity pattern
        if severity == 'low' and num_patterns == 1:
            return 'suspicious'
        
        return 'safe'
    
    def generate_recommendations(self, classification: str, dfa_result: Dict) -> List[Dict]:
        """Generate specific recommendations based on classification."""
        recommendations = []
        
        if classification == 'safe':
            recommendations.append({
                'type': 'general',
                'title': 'Your interaction appears safe',
                'description': 'No harassment patterns were detected. Continue to trust your instincts and remain aware of your surroundings.',
                'priority': 'low'
            })
        
        elif classification == 'suspicious':
            recommendations.append({
                'type': 'caution',
                'title': '⚠️ Stay Alert',
                'description': 'Potentially concerning patterns detected. Trust your instincts and remain vigilant. Your safety comes first.',
                'priority': 'medium'
            })
            recommendations.append({
                'type': 'boundaries',
                'title': 'Set Clear Boundaries',
                'description': 'Clearly communicate your boundaries. If the behavior continues or escalates, remove yourself from the situation and seek help.',
                'priority': 'medium'
            })
            recommendations.append({
                'type': 'document',
                'title': 'Keep Records',
                'description': 'Document any concerning interactions. Save messages or notes. This may help if the situation escalates.',
                'priority': 'medium'
            })
        
        elif classification == 'harassment':
            # High priority recommendations for harassment
            if dfa_result['severity'] == 'high':
                recommendations.append({
                    'type': 'emergency',
                    'title': '🚨 IMMEDIATE ACTION REQUIRED',
                    'description': 'High-severity harassment detected. Call 911 or emergency services immediately if you feel in danger. Your safety is the top priority.',
                    'priority': 'high'
                })
            
            recommendations.append({
                'type': 'safety',
                'title': 'Get to Safety',
                'description': 'Remove yourself from the situation immediately. Go to a public place or a trusted person\'s location. If you cannot leave safely, call emergency services.',
                'priority': 'high'
            })
            
            recommendations.append({
                'type': 'document',
                'title': 'Document Everything',
                'description': 'Save screenshots, messages, photos, or write detailed notes about what happened, when, where, and who was involved. This documentation may be crucial.',
                'priority': 'high'
            })
            
            recommendations.append({
                'type': 'support',
                'title': 'Contact Support Services',
                'description': 'Call a trusted friend, family member, or contact support hotlines. National Domestic Violence Hotline: 1-800-799-7233. Crisis Text Line: Text HOME to 741741.',
                'priority': 'high'
            })
            
            if dfa_result['severity'] == 'high':
                recommendations.append({
                    'type': 'legal',
                    'title': 'Report to Authorities',
                    'description': 'File a report with local police or relevant authorities. Consider seeking legal counsel. Keep all evidence safe.',
                    'priority': 'high'
                })
            
            recommendations.append({
                'type': 'prevent',
                'title': 'Block and Protect',
                'description': 'Block the harasser on all platforms. Change privacy settings. Inform trusted contacts about the situation.',
                'priority': 'medium'
            })
        
        return recommendations
    
    def generate_response_text(self, classification: str) -> str:
        """Generate a human-readable response message."""
        messages = {
            'safe': "Your interaction appears to be safe. No harassment patterns were detected.",
            'suspicious': "Some potentially concerning patterns were detected. Please exercise caution and trust your instincts.",
            'harassment': "Harassment patterns have been detected. Please prioritize your safety and consider the recommended actions."
        }
        return messages.get(classification, "Analysis complete.")
    
    def create_report(self, input_text: str, dfa_result: Dict, classification: str, recommendations: List[Dict]) -> Dict:
        """Create a comprehensive report of the analysis."""
        return {
            'input': input_text,
            'classification': classification,
            'message': self.generate_response_text(classification),
            'detected_patterns': dfa_result['patterns'],
            'severity': dfa_result['severity'],
            'recommendations': recommendations,
            'timestamp': self._get_timestamp()
        }
    
    def _get_timestamp(self) -> str:
        """Get current timestamp as string."""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

