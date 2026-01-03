// Frontend JavaScript for HARAYA Emergency App

document.addEventListener('DOMContentLoaded', function() {
    const analyzeBtn = document.getElementById('analyzeBtn');
    const inputText = document.getElementById('inputText');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');
    const error = document.getElementById('error');
    const emergencyBtn = document.getElementById('emergencyBtn');
    const shareLocationBtn = document.getElementById('shareLocationBtn');
    const contactHelpBtn = document.getElementById('contactHelpBtn');

    // Analyze button
    analyzeBtn.addEventListener('click', analyzeText);

    // Emergency button
    emergencyBtn.addEventListener('click', function() {
        if (confirm('Call Emergency Services (911)?')) {
            window.location.href = 'tel:911';
        }
    });

    // Share location button
    shareLocationBtn.addEventListener('click', shareLocation);

    // Contact help button
    contactHelpBtn.addEventListener('click', function() {
        showHelpContacts();
    });

    // Keyboard shortcut (Ctrl+Enter to analyze)
    inputText.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
            analyzeText();
        }
    });

    async function analyzeText() {
        const text = inputText.value.trim();

        if (!text) {
            showError('Please enter some text to analyze.');
            return;
        }

        // Show loading, hide results and error
        loading.classList.remove('hidden');
        results.classList.add('hidden');
        error.classList.add('hidden');

        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Analysis failed');
            }

            if (data.success) {
                displayResults(data.report);
                // Scroll to results
                results.scrollIntoView({ behavior: 'smooth', block: 'start' });
            } else {
                throw new Error(data.error || 'Analysis failed');
            }
        } catch (err) {
            showError('Error analyzing text: ' + err.message);
        } finally {
            loading.classList.add('hidden');
        }
    }

    function displayResults(report) {
        const classificationCard = document.getElementById('classificationCard');
        const statusBadge = document.getElementById('statusBadge');
        const classificationTitle = document.getElementById('classificationTitle');
        const classificationMessage = document.getElementById('classificationMessage');
        
        // Set classification styling
        classificationCard.className = 'classification-card ' + report.classification;
        statusBadge.textContent = report.classification.toUpperCase();
        statusBadge.className = 'status-badge ' + report.classification;
        classificationTitle.textContent = getClassificationTitle(report.classification);
        classificationMessage.textContent = report.message;

        // Display detected patterns
        const patternsSection = document.getElementById('patternsSection');
        const patternsList = document.getElementById('patternsList');
        
        if (report.detected_patterns && report.detected_patterns.length > 0) {
            patternsSection.classList.remove('hidden');
            patternsList.innerHTML = '';
            
            report.detected_patterns.forEach(pattern => {
                const patternItem = document.createElement('div');
                patternItem.className = 'pattern-item ' + pattern.severity;
                patternItem.innerHTML = `
                    <strong>Pattern: ${escapeHtml(pattern.pattern)}</strong>
                    <span class="severity ${pattern.severity}">${pattern.severity}</span>
                    ${pattern.description ? '<p>' + escapeHtml(pattern.description) + '</p>' : ''}
                `;
                patternsList.appendChild(patternItem);
            });
        } else {
            patternsSection.classList.add('hidden');
        }

        // Display recommendations
        const recommendationsList = document.getElementById('recommendationsList');
        recommendationsList.innerHTML = '';
        
        if (report.recommendations && report.recommendations.length > 0) {
            report.recommendations.forEach(rec => {
                const recItem = document.createElement('div');
                recItem.className = 'recommendation-item ' + rec.priority;
                recItem.innerHTML = `
                    <h4>${escapeHtml(rec.title)}</h4>
                    <p>${escapeHtml(rec.description)}</p>
                `;
                recommendationsList.appendChild(recItem);
            });
        }

        // Display report details
        const reportDetails = document.getElementById('reportDetails');
        reportDetails.innerHTML = `
            <p><strong>Input:</strong> ${escapeHtml(report.input.substring(0, 100))}${report.input.length > 100 ? '...' : ''}</p>
            <p><strong>Classification:</strong> ${report.classification.toUpperCase()}</p>
            <p><strong>Severity:</strong> ${report.severity.toUpperCase()}</p>
            <p><strong>Patterns Detected:</strong> ${report.detected_patterns.length}</p>
            <p><strong>Timestamp:</strong> ${report.timestamp}</p>
        `;

        // Show results
        results.classList.remove('hidden');

        // If harassment detected, show urgent alert
        if (report.classification === 'harassment') {
            showUrgentAlert();
        }
    }

    function getClassificationTitle(classification) {
        const titles = {
            'safe': '✅ Safe Interaction',
            'suspicious': '⚠️ Suspicious Activity Detected',
            'harassment': '🚨 HARASSMENT DETECTED'
        };
        return titles[classification] || 'Analysis Complete';
    }

    function showUrgentAlert() {
        // Add urgent styling/animation if needed
        const card = document.getElementById('classificationCard');
        card.style.animation = 'urgentPulse 2s infinite';
    }

    function shareLocation() {
        if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(
                function(position) {
                    const lat = position.coords.latitude;
                    const lon = position.coords.longitude;
                    const mapsUrl = `https://www.google.com/maps?q=${lat},${lon}`;
                    
                    if (navigator.share) {
                        navigator.share({
                            title: 'My Location',
                            text: 'I need help at this location',
                            url: mapsUrl
                        });
                    } else {
                        // Fallback: copy to clipboard or show URL
                        navigator.clipboard.writeText(mapsUrl).then(() => {
                            alert('Location copied to clipboard: ' + mapsUrl);
                        });
                    }
                },
                function(error) {
                    alert('Unable to get your location: ' + error.message);
                }
            );
        } else {
            alert('Geolocation is not supported by your browser.');
        }
    }

    function showHelpContacts() {
        // Scroll to emergency contacts section
        const contactsSection = document.querySelector('.emergency-contacts-section');
        if (contactsSection) {
            contactsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    }

    function showError(message) {
        error.textContent = message;
        error.classList.remove('hidden');
        results.classList.add('hidden');
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
});


