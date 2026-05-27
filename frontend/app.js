async function analyzeResume() {
    const resumeInput = document.getElementById('resume');
    const jobDescInput = document.getElementById('job_desc');
    const submitBtn = document.getElementById('submitBtn');
    const loading = document.getElementById('loading');
    const resultsDiv = document.getElementById('results');

    // Simple validation check
    if (!resumeInput.files[0] || !jobDescInput.value.trim()) {
        alert("Please upload a resume PDF and paste a job description first.");
        return;
    }

    const formData = new FormData();
    formData.append('file', resumeInput.files[0]);
    formData.append('job_description', jobDescInput.value);

    // Update UI states
    submitBtn.style.display = 'none';
    loading.style.display = 'block';
    resultsDiv.style.display = 'none';

    try {
        // Send data to our local Python FastAPI server
        const response = await fetch('http://127.0.0.1:8000/analyze', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();
        
        if (data.error) {
            alert("AI parsing issue. Check backend logs.");
            console.error(data.raw_response);
            return;
        }

        // Set the score
        document.getElementById('atsScore').innerText = `${data.ats_score}%`;
        
        // Helper function to map array values into clean visual blocks
        const renderTags = (containerId, tagsArray, extraClass = '') => {
            const container = document.getElementById(containerId);
            container.innerHTML = '';
            tagsArray.forEach(tag => {
                const span = document.createElement('span');
                span.className = `tag ${extraClass}`;
                span.innerText = tag;
                container.appendChild(span);
            });
        };

        // Render sections dynamically
        renderTags('extractedSkills', data.extracted_skills);
        renderTags('missingSkills', data.missing_skills, 'missing');
        renderTags('matchedRoles', data.matched_roles);
        
        // Inject suggestions text
        document.getElementById('suggestions').innerText = data.improvement_suggestions;
        
        // Show results segment
        resultsDiv.style.display = 'block';

    } catch (err) {
        console.error("Connection failed:", err);
        alert("Could not connect to the backend python server. Make sure it's running!");
    } finally {
        submitBtn.style.display = 'inline-block';
        loading.style.display = 'none';
    }
}