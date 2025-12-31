// Load analysis from sessionStorage
document.addEventListener('DOMContentLoaded', function() {
    const analysis = JSON.parse(sessionStorage.getItem('moneyAnalysis'));
    
    if (!analysis) {
        window.location.href = 'index.html';
        return;
    }
    
    // Populate results
    document.getElementById('ai-story').innerHTML = 
        `<div class="story-text">${analysis.story || analysis.explanation}</div>`;
    
    document.getElementById('score-display').innerHTML = `
        <div class="score-value" style="color: ${getScoreColor(analysis.score)}">
            ${analysis.score || analysis.riskLevel}
        </div>
        <div class="score-explanation">${analysis.scoreExplanation}</div>
    `;
    
    document.getElementById('score-explanation').textContent = 
        analysis.scoreExplanation || "Score based on work-money ratio";
    
    document.getElementById('month-end-shock').innerHTML = `
        <i class="fas fa-exclamation-triangle"></i>
        <div>${analysis.monthEndShock || "Pattern analysis loading..."}</div>
    `;
    
    document.getElementById('work-insight').innerHTML = `
        <i class="fas fa-bolt"></i>
        <div>${analysis.workMoneyAha || "Calculating work-to-money ratio..."}</div>
    `;
    
    document.getElementById('ai-advice').innerHTML = `
        <i class="fas fa-star"></i>
        <div><strong>AI Suggests:</strong> ${analysis.advice || "Review your biggest expense category"}</div>
    `;
    
    // Add result-specific styles
    addResultStyles();
    
    // Setup chatbot
    setupChatbot(analysis.metrics || analysis);
});

function getScoreColor(scoreText) {
    if (scoreText.includes('🟢') || scoreText.includes('Low')) return '#28a745';
    if (scoreText.includes('🟠') || scoreText.includes('Medium')) return '#ffa502';
    return '#ff4757';
}

function addResultStyles() {
    const style = document.createElement('style');
    style.textContent = `
        .result-section {
            margin-bottom: 30px;
            padding: 25px;
            border-radius: 16px;
            background: #f9f9f9;
            border-left: 5px solid #667eea;
        }
        
        .result-section h2 {
            display: flex;
            align-items: center;
            gap: 12px;
            color: #333;
            margin-bottom: 20px;
            font-size: 22px;
        }
        
        .story-box {
            background: white;
            padding: 25px;
            border-radius: 12px;
            line-height: 1.8;
            color: #444;
            font-size: 17px;
            border: 2px solid #e8f4ff;
        }
        
        .score-box, .shock-box, .insight-box, .advice-box {
            background: white;
            padding: 25px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            gap: 20px;
            font-size: 18px;
        }
        
        .score-value {
            font-size: 24px;
            font-weight: 700;
            padding: 10px 25px;
            border-radius: 50px;
            background: #f8f9ff;
        }
        
        .chatbot-section {
            margin-top: 40px;
            padding: 25px;
            background: linear-gradient(135deg, #f8f9ff, #eef2ff);
            border-radius: 16px;
        }
        
        .chat-examples {
            display: flex;
            gap: 15px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        
        .chat-question {
            padding: 12px 20px;
            background: white;
            border: 2px solid #e0e0e0;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.3s;
            font-size: 15px;
        }
        
        .chat-question:hover {
            border-color: #667eea;
            transform: translateY(-2px);
        }
        
        .chat-response {
            background: white;
            padding: 25px;
            border-radius: 12px;
            min-height: 100px;
            line-height: 1.7;
            color: #444;
            border-left: 4px solid #667eea;
        }
        
        .actions-section {
            display: flex;
            gap: 15px;
            margin-top: 40px;
            justify-content: center;
        }
        
        .action-btn {
            padding: 15px 25px;
            border-radius: 12px;
            border: none;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 10px;
            transition: all 0.3s;
        }
        
        .share-btn { background: #4267B2; color: white; }
        .pdf-btn { background: #FF6B6B; color: white; }
        .new-btn { background: #28a745; color: white; text-decoration: none; }
        
        .action-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.1);
        }
        
        .disclaimer-box {
            background: rgba(255,255,255,0.9);
            padding: 20px;
            border-radius: 12px;
            margin-top: 30px;
            display: flex;
            gap: 15px;
            align-items: center;
            color: #666;
        }
    `;
    document.head.appendChild(style);
}

// Simple chatbot simulation
function setupChatbot(metrics) {
    const questions = document.querySelectorAll('.chat-question');
    const responseBox = document.getElementById('chat-response');
    
    // Pre-defined AI responses based on metrics
    const responseMap = {
        "Why am I always broke?": `Based on your numbers: You earn ₹${metrics.rawData?.income || 0}/month but ₹${metrics.rawData?.fixed || 0} is already committed. With ₹${metrics.rawData?.spending || 0} in spending, you have ₹${metrics.disposable || 0} left. The issue isn't income, it's allocation.`,
        "What should I change first?": `Start with your biggest flexible expense. If you reduce ₹${Math.round((metrics.rawData?.spending || 0) * 0.1)} from monthly spending (10%), you could save ₹${Math.round((metrics.rawData?.spending || 0) * 0.1 * 12)} annually.`,
        "Is my income low?": `Your daily earning is ₹${metrics.dailyEarn || 0}. Compared to fixed costs of ₹${metrics.rawData?.fixed || 0}, ${metrics.workdaysForFixed || 0} workdays just cover basics. Focus on increasing disposable income first.`
    };
    
    questions.forEach(btn => {
        btn.addEventListener('click', function() {
            const question = this.getAttribute('data-q');
            const response = responseMap[question] || 
                `Looking at your pattern: ${metrics.workdaysForFixed || 0} workdays cover fixed costs. Try tracking spending for 3 days to see where money goes.`;
            
            responseBox.innerHTML = `
                <div class="question"><strong>You asked:</strong> "${question}"</div>
                <div class="answer"><strong>AI says:</strong> ${response}</div>
            `;
            
            // Add typing effect
            responseBox.style.opacity = '0.7';
            setTimeout(() => {
                responseBox.style.opacity = '1';
            }, 300);
        });
    });
}

// Share functionality
document.getElementById('share-btn')?.addEventListener('click', function() {
    const story = document.querySelector('.story-text')?.textContent || 'AI money insight';
    const text = `My Money Story: ${story.substring(0, 100)}...\n\nGenerated by MoneySnap AI`;
    
    if (navigator.share) {
        navigator.share({
            title: 'My Money Insight',
            text: text,
            url: window.location.href
        });
    } else {
        navigator.clipboard.writeText(text);
        alert('Insight copied to clipboard!');
    }
});

// PDF generation simulation
document.getElementById('pdf-btn')?.addEventListener('click', function() {
    this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Creating PDF...';
    
    setTimeout(() => {
        this.innerHTML = '<i class="fas fa-file-pdf"></i> PDF Created!';
        alert('PDF summary created! (This would download in a real implementation)');
        
        setTimeout(() => {
            this.innerHTML = '<i class="fas fa-file-pdf"></i> Save as PDF';
        }, 2000);
    }, 1500);
});