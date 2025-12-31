/**
 * MONEYSNAP AI - Frontend Logic
 * Business Purpose: Turn financial confusion into clarity in 2 minutes
 * USP: AI-powered money storytelling without tracking or login
 * Now with Investment Features!
 */

class MoneySnapAI {
    constructor() {
        this.userData = null;
        this.aiInsights = null;
        this.init();
    }

    init() {
        console.log('💰 MoneySnap AI Initializing...');
        this.bindEvents();
        this.checkForStoredData();
    }

    bindEvents() {
        // Analyze button
        document.getElementById('analyze-btn').addEventListener('click', () => this.analyzeMoney());
        
        // Back button
        document.getElementById('back-btn').addEventListener('click', () => this.showScreen('input-screen'));
        
        // Quick questions
        document.querySelectorAll('.quick-q').forEach(btn => {
            btn.addEventListener('click', (e) => this.askQuickQuestion(e.target.dataset.q));
        });
        
        // Send chat
        document.getElementById('send-chat').addEventListener('click', () => this.sendChatMessage());
        document.getElementById('chat-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendChatMessage();
        });
        
        // Action button
        document.querySelector('.btn-action').addEventListener('click', () => {
            alert('✅ Great! Try this for one month and see the difference.');
        });
        
        // Share button
        document.querySelector('.btn-share').addEventListener('click', () => {
            const text = "Just used @MoneySnapAI - understood my money story in 2 minutes! No tracking, no login. Try it if you make good money but feel broke.";
            navigator.clipboard.writeText(text);
            alert('📋 Link copied to clipboard! Share with friends who need money clarity.');
        });
        
        // Investment Plan Button
        const showPlanBtn = document.getElementById('show-investment-plan');
        if (showPlanBtn) {
            showPlanBtn.addEventListener('click', () => this.showInvestmentPlan());
        }
        
        // Investment Modal Close
        const modalClose = document.querySelector('.modal-close');
        if (modalClose) {
            modalClose.addEventListener('click', () => this.closeInvestmentModal());
        }
        
        // Investment Save Plan
        const savePlanBtn = document.getElementById('save-plan');
        if (savePlanBtn) {
            savePlanBtn.addEventListener('click', () => this.saveInvestmentPlan());
        }
        
        // Investment Share Plan
        const sharePlanBtn = document.getElementById('share-plan');
        if (sharePlanBtn) {
            sharePlanBtn.addEventListener('click', () => this.shareInvestmentPlan());
        }
    }

    checkForStoredData() {
        // Check if we have demo data to show
        const demoMode = true; // Set to false in production
        
        if (demoMode) {
            // Pre-fill with demo data for testing
            document.getElementById('income').value = '75000';
            document.getElementById('fixed').value = '35000';
            document.getElementById('spending').value = '25000';
            document.getElementById('workdays').value = '22';
            document.getElementById('savings').value = '5000';
        }
    }

    validateInputs() {
        const inputs = ['income', 'fixed', 'spending', 'workdays', 'savings'];
        let isValid = true;
        
        inputs.forEach(id => {
            const input = document.getElementById(id);
            const value = parseFloat(input.value);
            
            if (isNaN(value) || value < 0) {
                input.style.borderColor = 'var(--danger)';
                isValid = false;
            } else {
                input.style.borderColor = '';
            }
        });
        
        return isValid;
    }

    async analyzeMoney() {
        console.log('🧠 Starting money analysis...');
        
        // Validate inputs
        if (!this.validateInputs()) {
            alert('Please enter valid numbers for all fields');
            return;
        }
        
        // Collect user data
        this.userData = {
            income: parseFloat(document.getElementById('income').value),
            fixed: parseFloat(document.getElementById('fixed').value),
            spending: parseFloat(document.getElementById('spending').value),
            workdays: parseFloat(document.getElementById('workdays').value),
            savings: parseFloat(document.getElementById('savings').value),
            timestamp: new Date().toISOString()
        };
        
        console.log('📊 User Data:', this.userData);
        
        // Show loading screen
        this.showScreen('loading-screen');
        
        // Animate loading steps
        this.animateLoadingSteps();
        
        // Perform local calculations
        const calculations = this.performCalculations();
        
        try {
            // Send to AI backend
            console.log('🤖 Calling AI backend...');
            const aiResponse = await this.callAI(calculations);
            
            // Store insights
            this.aiInsights = {
                ...calculations,
                ...aiResponse
            };
            
            console.log('🎯 AI Insights:', this.aiInsights);
            
            // Simulate AI processing time
            setTimeout(() => {
                this.showResults();
            }, 2000);
            
        } catch (error) {
            console.error('AI Error:', error);
            // Fallback to local insights if AI fails
            this.aiInsights = {
                ...calculations,
                story: this.generateFallbackStory(calculations),
                advice: this.generateFallbackAdvice(calculations)
            };
            
            setTimeout(() => {
                this.showResults();
            }, 2000);
        }
    }

    performCalculations() {
        const d = this.userData;
        
        // Core calculations (business logic)
        const dailyEarning = d.income / d.workdays;
        const fixedCostDays = d.fixed / dailyEarning;
        const disposableIncome = d.income - d.fixed;
        const spendingRatio = (d.spending / disposableIncome) * 100;
        const savingsRate = (d.savings / d.income) * 100;
        
        // Pattern detection (business rules)
        const busyButBrokeScore = Math.min(100, Math.max(0, 
            (d.spending / disposableIncome * 70) + 
            ((d.income - d.savings) / d.income * 30)
        ));
        
        const monthEndDay = Math.floor(30 - (d.savings / dailyEarning));
        const moneyPersonality = this.detectMoneyPersonality(d);
        
        return {
            dailyEarning: Math.round(dailyEarning),
            fixedCostDays: Math.ceil(fixedCostDays),
            disposableIncome: Math.round(disposableIncome),
            spendingRatio: Math.round(spendingRatio),
            savingsRate: Math.round(savingsRate),
            busyButBrokeScore: Math.round(busyButBrokeScore),
            monthEndDay: monthEndDay,
            moneyPersonality: moneyPersonality,
            riskLevel: this.getRiskLevel(busyButBrokeScore)
        };
    }

    detectMoneyPersonality(data) {
        // Business logic: Detect user's money personality
        const savingsRatio = data.savings / data.income;
        const spendingRatio = data.spending / (data.income - data.fixed);
        
        if (savingsRatio > 0.2) return 'The Controller';
        if (savingsRatio < 0.05) return 'The Optimist';
        if (spendingRatio > 0.9) return 'The Martyr';
        if (data.savings === 0 && data.spending > data.income - data.fixed) return 'The Avoider';
        return 'The Overthinker';
    }

    getRiskLevel(score) {
        if (score >= 80) return { level: '🟥 High Risk', color: '#ef4444' };
        if (score >= 60) return { level: '🟠 Medium Risk', color: '#f59e0b' };
        if (score >= 40) return { level: '🟡 Low Risk', color: '#eab308' };
        return { level: '🟢 Good Health', color: '#10b981' };
    }

    async callAI(calculations) {
        try {
            // For demo purposes, we'll use a local AI simulation
            // In production, this would call your Flask backend
            
            return await this.simulateAIResponse(calculations);
            
        } catch (error) {
            console.warn('Using fallback AI simulation');
            return this.simulateAIResponse(calculations);
        }
    }

    simulateAIResponse(calc) {
        // AI-simulated responses based on calculations
        return new Promise(resolve => {
            setTimeout(() => {
                const stories = [
                    `You earn ₹${this.formatNumber(this.userData.income)} per month, which is good money. However, ₹${this.formatNumber(this.userData.fixed)} is already committed to fixed costs before the month even starts. This means ${calc.fixedCostDays} of your ${this.userData.workdays} workdays just cover the essentials. That's why you feel stressed - not because you're bad with money, but because your money has too many jobs before it even reaches you.`,
                    
                    `Here's what's happening: Your first ${calc.fixedCostDays} workdays each month only pay for necessities. The money you actually get to use comes from the remaining days. But with ₹${this.formatNumber(this.userData.spending)} in monthly spending, you're left with little room. The good news? You're saving ₹${this.formatNumber(this.userData.savings)} - that's a ${calc.savingsRate}% savings rate, which shows discipline.`,
                    
                    `Your pattern shows you're a "${calc.moneyPersonality}". This means you ${this.getPersonalityInsight(calc.moneyPersonality)}. Understanding this pattern is the first step to changing it.`
                ];
                
                const adviceList = [
                    `Try this: On payday, immediately move ₹${Math.round(this.userData.income * 0.1)} to a separate account you don't see daily.`,
                    `One change: Track spending only from day ${calc.monthEndDay - 7} to ${calc.monthEndDay} each month.`,
                    `Simple fix: Add a 24-hour waiting period for any purchase over ₹${Math.round(this.userData.dailyEarning * 0.5)}.`,
                    `Action step: Calculate your daily earning (₹${calc.dailyEarning}) before any non-essential purchase.`,
                    `Try this month: No spending after day ${calc.monthEndDay - 3}. See how it feels.`
                ];
                
                resolve({
                    story: stories.join(' '),
                    advice: adviceList[Math.floor(Math.random() * adviceList.length)],
                    riskText: `${calc.riskLevel.level}: You work ${this.userData.workdays} days/month, but ${calc.spendingRatio}% of your disposable income disappears.`,
                    monthEndText: `Money feels fine until around day ${calc.monthEndDay}, then bills and spending hit together.`,
                    workInsight: `You earn ₹${calc.dailyEarning} per workday. First ${calc.fixedCostDays} days = fixed costs. Real earning starts after.`
                });
            }, 1500);
        });
    }

    getPersonalityInsight(personality) {
        const insights = {
            'The Controller': 'tend to budget perfectly but may miss life enjoyment. Your discipline is strong!',
            'The Optimist': 'believe more money will come, so current spending feels justified. Your optimism is a strength!',
            'The Martyr': 'often pay for others while neglecting your own financial health. Your generosity is admirable!',
            'The Avoider': 'delay dealing with money until there\'s a crisis. Your peace of mind matters!',
            'The Overthinker': 'analyze every detail but struggle to take action. Your attention to detail is valuable!'
        };
        return insights[personality] || 'have a unique relationship with money worth understanding better.';
    }

    generateFallbackStory(calc) {
        // Fallback if AI fails
        return `You earn ₹${this.formatNumber(this.userData.income)} monthly. After ₹${this.formatNumber(this.userData.fixed)} in fixed costs, you have ₹${this.formatNumber(calc.disposableIncome)} left. You spend about ₹${this.formatNumber(this.userData.spending)} of that, leaving ₹${this.formatNumber(this.userData.savings)} saved. That's a ${calc.savingsRate}% savings rate. The challenge: ${calc.fixedCostDays} of your ${this.userData.workdays} workdays only cover essentials.`;
    }

    generateFallbackAdvice(calc) {
        return `Try tracking spending only in the last week of the month (days ${calc.monthEndDay - 7} to ${calc.monthEndDay}).`;
    }

    showResults() {
        this.showScreen('results-screen');
        this.updateResultsUI();
        this.generateCalendar();
        this.analyzeInvestmentPotential(); // Call investment analysis
    }

    updateResultsUI() {
        if (!this.aiInsights) return;
        
        // Update AI Story
        document.getElementById('ai-story').textContent = this.aiInsights.story;
        
        // Update Score
        const scoreCircle = document.getElementById('score-circle');
        const scoreValue = document.getElementById('score-circle').querySelector('.score-value');
        const scoreTitle = document.getElementById('score-title');
        const scoreText = document.getElementById('score-text');
        
        if (scoreCircle) {
            scoreCircle.style.background = `conic-gradient(${this.aiInsights.riskLevel.color} ${this.aiInsights.busyButBrokeScore}%, var(--border) ${this.aiInsights.busyButBrokeScore}% 100%)`;
        }
        
        if (scoreValue) scoreValue.textContent = `${this.aiInsights.busyButBrokeScore}%`;
        if (scoreTitle) scoreTitle.textContent = this.aiInsights.riskLevel.level;
        if (scoreText) scoreText.textContent = this.aiInsights.riskText;
        
        // Update Month End
        document.getElementById('month-end-text').textContent = this.aiInsights.monthEndText;
        
        // Update Work Insight
        document.getElementById('daily-earnings').textContent = `₹${this.formatNumber(this.aiInsights.dailyEarning)}`;
        document.getElementById('work-insight-text').textContent = this.aiInsights.workInsight;
        
        // Update Advice
        document.getElementById('advice-text').textContent = this.aiInsights.advice;
    }

    generateCalendar() {
        const calendarDays = document.querySelector('.calendar-days');
        if (!calendarDays) return;
        
        calendarDays.innerHTML = '';
        
        const monthEndDay = this.aiInsights?.monthEndDay || 18;
        
        for (let day = 1; day <= 30; day++) {
            const dayElement = document.createElement('div');
            dayElement.className = 'day';
            dayElement.textContent = day;
            
            if (day <= this.userData.workdays) {
                // Work days
                dayElement.style.background = 'rgba(99, 102, 241, 0.1)';
                dayElement.style.border = '1px solid rgba(99, 102, 241, 0.3)';
            }
            
            if (day <= this.aiInsights.fixedCostDays) {
                // Fixed cost days
                dayElement.style.background = 'rgba(239, 68, 68, 0.1)';
                dayElement.style.border = '1px solid rgba(239, 68, 68, 0.3)';
            }
            
            if (day > monthEndDay) {
                // Month-end crunch days
                dayElement.style.background = 'rgba(245, 158, 11, 0.2)';
                dayElement.style.border = '1px solid rgba(245, 158, 11, 0.5)';
                dayElement.style.fontWeight = '700';
            }
            
            if (day === monthEndDay) {
                dayElement.style.background = 'var(--warning)';
                dayElement.style.color = 'white';
                dayElement.innerHTML = `${day}<br>💥`;
            }
            
            calendarDays.appendChild(dayElement);
        }
    }

    async askQuickQuestion(question) {
        const chatMessages = document.getElementById('chat-messages');
        const chatInput = document.getElementById('chat-input');
        
        if (!chatMessages || !chatInput) return;
        
        // Add user message
        const userMsg = document.createElement('div');
        userMsg.className = 'message user-message';
        userMsg.style.marginLeft = 'auto';
        userMsg.style.background = 'rgba(99, 102, 241, 0.2)';
        userMsg.style.border = '1px solid rgba(99, 102, 241, 0.3)';
        userMsg.innerHTML = `<p><strong>You:</strong> ${question}</p>`;
        chatMessages.appendChild(userMsg);
        
        // Clear input
        chatInput.value = '';
        
        // Scroll to bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;
        
        // Simulate AI thinking
        setTimeout(() => {
            const aiResponse = this.generateQuickAnswer(question);
            
            const aiMsg = document.createElement('div');
            aiMsg.className = 'message ai-message';
            aiMsg.innerHTML = `<p><strong>AI:</strong> ${aiResponse}</p>`;
            chatMessages.appendChild(aiMsg);
            
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }, 1000);
    }

    generateQuickAnswer(question) {
        const answers = {
            'Why am I always broke?': `Based on your numbers: You earn ₹${this.formatNumber(this.userData.income)} but ₹${this.formatNumber(this.userData.fixed)} is already spoken for. That leaves just ₹${this.formatNumber(this.aiInsights.disposableIncome)} for ${30 - this.aiInsights.fixedCostDays} days. At ₹${Math.round(this.aiInsights.disposableIncome / (30 - this.aiInsights.fixedCostDays))}/day for spending, it's tight. You're not broke - your money is over-committed.`,
            
            'What should I change first?': `Start with ONE thing: ${this.aiInsights.advice.toLowerCase()} That's it. Don't change everything at once. Small, consistent changes create big results over time.`,
            
            'Is my income low?': `Your income of ₹${this.formatNumber(this.userData.income)}/month puts you in the top 20% of Indian earners. The issue isn't income level, it's income allocation. ${this.aiInsights.fixedCostDays} days of work just cover essentials. That's the real issue to address.`
        };
        
        return answers[question] || `Based on your data: ${this.aiInsights.story.split('.')[0]}. Would you like me to elaborate on any specific aspect?`;
    }

    sendChatMessage() {
        const input = document.getElementById('chat-input');
        const question = input.value.trim();
        
        if (question) {
            this.askQuickQuestion(question);
        }
    }

    animateLoadingSteps() {
        const steps = document.querySelectorAll('.loading-steps .step');
        steps.forEach((step, index) => {
            setTimeout(() => {
                step.classList.add('active');
            }, index * 800);
        });
    }

    showScreen(screenId) {
        // Hide all screens
        document.querySelectorAll('.screen').forEach(screen => {
            screen.classList.remove('active');
        });
        
        // Show requested screen
        document.getElementById(screenId).classList.add('active');
    }

    formatNumber(num) {
        return new Intl.NumberFormat('en-IN').format(num);
    }

    // ===== INVESTMENT METHODS =====
    
    analyzeInvestmentPotential() {
        console.log('💰 Analyzing investment potential...');
        
        if (!this.userData || !this.aiInsights) {
            console.error('No user data available for investment analysis');
            return;
        }
        
        // Calculate investment metrics
        const investmentData = this.calculateInvestmentMetrics();
        
        // Update investment UI
        this.updateInvestmentUI(investmentData);
    }

    calculateInvestmentMetrics() {
        const d = this.userData;
        const c = this.aiInsights;
        
        // Core investment metrics
        const investableIncome = Math.max(0, d.income - d.fixed - d.spending);
        const emergencyFundMonths = (d.savings / ((d.fixed + d.spending) / 30)) || 0;
        const savingsRate = c.savingsRate;
        
        // Investment personality based on existing data
        let investPersonality = '🧠 Analytical Investor';
        let riskTolerance = 60; // 0-100 scale
        let actionSpeed = 40; // 0-100 scale
        
        if (c.moneyPersonality === 'The Optimist') {
            investPersonality = '🚀 Growth Seeker';
            riskTolerance = 75;
            actionSpeed = 70;
        } else if (c.moneyPersonality === 'The Controller') {
            investPersonality = '🛡️ Conservative Investor';
            riskTolerance = 40;
            actionSpeed = 30;
        } else if (c.moneyPersonality === 'The Avoider') {
            investPersonality = '😰 Risk Averse';
            riskTolerance = 25;
            actionSpeed = 20;
        }
        
        // Investment readiness score
        const readinessScore = Math.min(100, Math.max(0,
            (Math.min(emergencyFundMonths, 3) / 3 * 40) + // Emergency fund (40% weight)
            (Math.min(savingsRate, 30) / 30 * 40) +       // Savings rate (40% weight)
            (riskTolerance / 100 * 20)                    // Risk tolerance (20% weight)
        ));
        
        // Investment suggestions
        const suggestions = this.generateInvestmentSuggestions(d, c, investableIncome);
        
        // Growth projections
        const projections = this.calculateGrowthProjections(d, investableIncome);
        
        return {
            investPersonality,
            personalityDesc: this.getInvestmentPersonalityDescription(investPersonality),
            riskTolerance,
            actionSpeed,
            readinessScore: Math.round(readinessScore),
            emergencyFundMonths: emergencyFundMonths.toFixed(1),
            investableIncome,
            savingsRate,
            suggestions,
            projections
        };
    }

    getInvestmentPersonalityDescription(personality) {
        const descriptions = {
            '🧠 Analytical Investor': 'You research carefully but may delay action due to over-analysis',
            '🚀 Growth Seeker': 'You aim for high returns and are willing to take calculated risks',
            '🛡️ Conservative Investor': 'You prioritize safety and stable returns over high growth',
            '😰 Risk Averse': 'You prefer guaranteed returns even if they are lower'
        };
        return descriptions[personality] || 'You have a balanced approach to investing';
    }

    generateInvestmentSuggestions(userData, calculations, investableAmount) {
        const suggestions = [];
        const monthlyInvest = Math.max(500, Math.min(investableAmount * 0.3, 5000));
        
        // Low risk suggestion
        suggestions.push({
            risk: 'low',
            icon: '🛡️',
            title: 'Start Small & Safe',
            description: `Begin with ₹${Math.round(monthlyInvest * 0.3)}/month in Liquid Funds`,
            amount: Math.round(monthlyInvest * 0.3)
        });
        
        // Medium risk suggestion
        suggestions.push({
            risk: 'medium',
            icon: '⚖️',
            title: 'Balance Growth & Safety',
            description: `Add ₹${Math.round(monthlyInvest * 0.5)}/month to Index Funds`,
            amount: Math.round(monthlyInvest * 0.5)
        });
        
        // High risk suggestion (only if risk tolerance > 50)
        if (calculations.riskLevel.level !== '🟥 High Risk') {
            suggestions.push({
                risk: 'high',
                icon: '📈',
                title: 'Future Growth Potential',
                description: `Consider ₹${Math.round(monthlyInvest * 0.2)}/month in Equity Funds`,
                amount: Math.round(monthlyInvest * 0.2)
            });
        }
        
        return suggestions;
    }

    calculateGrowthProjections(userData, monthlyInvestment) {
        const projections = [];
        const monthlyInvest = Math.max(1000, monthlyInvestment || userData.savings);
        
        // Conservative growth rates based on investment type mix
        const growthRates = {
            conservative: 0.06,  // 6% annual for low-risk portfolio
            balanced: 0.09,      // 9% annual for balanced portfolio
            aggressive: 0.12     // 12% annual for growth portfolio
        };
        
        // Calculate projections for different timeframes
        const calculateFutureValue = (months, annualRate) => {
            const monthlyRate = annualRate / 12;
            let futureValue = 0;
            for (let i = 0; i < months; i++) {
                futureValue = (futureValue + monthlyInvest) * (1 + monthlyRate);
            }
            return futureValue;
        };
        
        // 6 months projection (balanced portfolio)
        const sixMonthValue = calculateFutureValue(6, growthRates.balanced);
        const sixMonthGain = sixMonthValue - (monthlyInvest * 6);
        
        // 1 year projection
        const oneYearValue = calculateFutureValue(12, growthRates.balanced);
        const oneYearGain = oneYearValue - (monthlyInvest * 12);
        
        // 3 years projection (more aggressive as time increases)
        const threeYearValue = calculateFutureValue(36, growthRates.aggressive);
        const threeYearGain = threeYearValue - (monthlyInvest * 36);
        
        projections.push({
            timeframe: '6 Months',
            value: Math.round(sixMonthValue),
            gain: Math.round(sixMonthGain),
            monthlyInvestment: monthlyInvest
        });
        
        projections.push({
            timeframe: '1 Year',
            value: Math.round(oneYearValue),
            gain: Math.round(oneYearGain),
            monthlyInvestment: monthlyInvest
        });
        
        projections.push({
            timeframe: '3 Years',
            value: Math.round(threeYearValue),
            gain: Math.round(threeYearGain),
            monthlyInvestment: monthlyInvest
        });
        
        return projections;
    }

    updateInvestmentUI(investmentData) {
        console.log('📈 Updating investment UI with:', investmentData);
        
        // Update investment personality
        const investPersonalityEl = document.getElementById('invest-personality');
        if (investPersonalityEl) {
            investPersonalityEl.innerHTML = `<span>${investmentData.investPersonality}</span>`;
        }
        
        const personalityDescEl = document.getElementById('personality-desc');
        if (personalityDescEl) {
            personalityDescEl.textContent = investmentData.personalityDesc;
        }
        
        // Update risk tolerance bars
        const riskToleranceBar = document.getElementById('risk-tolerance-bar');
        const riskToleranceText = document.getElementById('risk-tolerance');
        if (riskToleranceBar && riskToleranceText) {
            riskToleranceBar.style.width = `${investmentData.riskTolerance}%`;
            riskToleranceText.textContent = this.getRiskLabel(investmentData.riskTolerance);
        }
        
        const actionSpeedBar = document.getElementById('action-speed-bar');
        const actionSpeedText = document.getElementById('action-speed');
        if (actionSpeedBar && actionSpeedText) {
            actionSpeedBar.style.width = `${investmentData.actionSpeed}%`;
            actionSpeedText.textContent = this.getActionSpeedLabel(investmentData.actionSpeed);
        }
        
        // Update readiness score
        const readinessScoreEl = document.getElementById('readiness-score');
        const scoreCircle = document.querySelector('.score-circle-large');
        if (readinessScoreEl && scoreCircle) {
            readinessScoreEl.textContent = investmentData.readinessScore;
            scoreCircle.style.background = 
                `conic-gradient(#10b981 0% ${investmentData.readinessScore}%, var(--border) ${investmentData.readinessScore}% 100%)`;
        }
        
        // Update breakdown bars based on actual data
        this.updateBreakdownBars(investmentData);
        
        // Update suggestions
        this.updateInvestmentSuggestions(investmentData.suggestions);
    }

    getRiskLabel(score) {
        if (score >= 80) return 'Very High';
        if (score >= 60) return 'High';
        if (score >= 40) return 'Medium';
        if (score >= 20) return 'Low';
        return 'Very Low';
    }

    getActionSpeedLabel(score) {
        if (score >= 80) return 'Very Fast';
        if (score >= 60) return 'Fast';
        if (score >= 40) return 'Moderate';
        if (score >= 20) return 'Slow';
        return 'Very Slow';
    }

    updateBreakdownBars(investmentData) {
        // Update emergency fund bar
        const emergencyMonths = parseFloat(investmentData.emergencyFundMonths);
        const emergencyPercent = Math.min(100, (emergencyMonths / 3) * 100);
        const emergencyBar = document.querySelector('.breakdown-fill.good');
        if (emergencyBar) {
            emergencyBar.style.width = `${emergencyPercent}%`;
        }
        
        // Update debt freedom (simplified - assuming no debt if savings positive)
        const debtPercent = investmentData.savingsRate > 0 ? 60 : 30;
        const debtBar = document.querySelector('.breakdown-fill.medium');
        if (debtBar) {
            debtBar.style.width = `${debtPercent}%`;
        }
        
        // Update savings rate
        const savingsPercent = Math.min(100, investmentData.savingsRate * 3);
        const savingsBar = document.querySelector('.breakdown-fill.low');
        if (savingsBar) {
            savingsBar.style.width = `${savingsPercent}%`;
        }
        
        // Update values
        const breakdownValues = document.querySelectorAll('.breakdown-value');
        if (breakdownValues.length >= 3) {
            breakdownValues[0].textContent = emergencyMonths >= 3 ? 'Good ✓' : 'Needs Work';
            breakdownValues[1].textContent = investmentData.savingsRate > 10 ? 'Good ✓' : 'Medium ⚠️';
            breakdownValues[2].textContent = investmentData.savingsRate > 20 ? 'Excellent!' : 'Needs Work';
        }
    }

    updateInvestmentSuggestions(suggestions) {
        const suggestionList = document.querySelector('.suggestion-list');
        if (!suggestionList) return;
        
        suggestionList.innerHTML = '';
        
        suggestions.forEach(suggestion => {
            const suggestionElement = document.createElement('div');
            suggestionElement.className = 'suggestion';
            suggestionElement.setAttribute('data-risk', suggestion.risk);
            
            suggestionElement.innerHTML = `
                <div class="suggestion-icon">${suggestion.icon}</div>
                <div class="suggestion-text">
                    <h4>${suggestion.title}</h4>
                    <p>${suggestion.description}</p>
                    <span class="suggestion-tag">${suggestion.risk.charAt(0).toUpperCase() + suggestion.risk.slice(1)} Risk</span>
                </div>
            `;
            
            suggestionList.appendChild(suggestionElement);
        });
    }

    showInvestmentPlan() {
        const modal = document.getElementById('investment-modal');
        if (modal) {
            this.populateInvestmentModal();
            modal.classList.add('active');
        }
    }

    closeInvestmentModal() {
        const modal = document.getElementById('investment-modal');
        if (modal) {
            modal.classList.remove('active');
        }
    }

    populateInvestmentModal() {
        if (!this.userData || !this.aiInsights) return;
        
        // Calculate investment data
        const investmentData = this.calculateInvestmentMetrics();
        
        // Current situation
        const currentHTML = `
            <li><strong>Monthly Income:</strong> ₹${this.formatNumber(this.userData.income)}</li>
            <li><strong>Fixed Costs:</strong> ₹${this.formatNumber(this.userData.fixed)}</li>
            <li><strong>Monthly Spending:</strong> ₹${this.formatNumber(this.userData.spending)}</li>
            <li><strong>Current Savings:</strong> ₹${this.formatNumber(this.userData.savings)}</li>
            <li><strong>Available for Investment:</strong> ₹${this.formatNumber(Math.round(investmentData.investableIncome))}</li>
            <li><strong>Risk Profile:</strong> ${this.getRiskLabel(investmentData.riskTolerance)} (${investmentData.riskTolerance}/100)</li>
            <li><strong>Investment Personality:</strong> ${investmentData.investPersonality}</li>
        `;
        
        // Plan timeline
        const monthlyInvest = Math.max(1000, Math.min(investmentData.investableIncome * 0.3, 5000));
        const emergencyFundNeeded = Math.round((this.userData.fixed + this.userData.spending) / 30 * 90);
        
        const planHTML = `
            <div class="plan-month">
                <h4>Months 1-2</h4>
                <p>Build emergency fund to ₹${this.formatNumber(emergencyFundNeeded)}</p>
                <span class="plan-amount">₹${this.formatNumber(Math.round(monthlyInvest * 1.5))}/month</span>
            </div>
            <div class="plan-month">
                <h4>Months 3-4</h4>
                <p>Start ₹${this.formatNumber(Math.round(monthlyInvest * 0.6))} SIP in Index Funds</p>
                <span class="plan-amount">50% equity, 50% debt</span>
            </div>
            <div class="plan-month">
                <h4>Months 5-6</h4>
                <p>Add ₹${this.formatNumber(Math.round(monthlyInvest * 0.4))} to Liquid Funds</p>
                <span class="plan-amount">Build short-term corpus</span>
            </div>
        `;
        
        // Growth projections
        const projectionsHTML = investmentData.projections.map(proj => `
            <div class="projection-item">
                <span class="projection-label">${proj.timeframe}</span>
                <span class="projection-value">₹${this.formatNumber(proj.value)}</span>
                <span class="projection-gain">+₹${this.formatNumber(proj.gain)} gains</span>
            </div>
        `).join('');
        
        // Update modal content
        const modalBody = document.querySelector('.modal-body');
        if (modalBody) {
            const planSummary = modalBody.querySelector('.plan-summary');
            if (planSummary) {
                planSummary.innerHTML = `
                    <div class="plan-card">
                        <h3>📊 Current Situation</h3>
                        <ul>${currentHTML}</ul>
                    </div>
                    
                    <div class="plan-card">
                        <h3>🎯 6-Month Plan</h3>
                        <div class="plan-timeline">${planHTML}</div>
                    </div>
                    
                    <div class="plan-card">
                        <h3>📈 Expected Growth</h3>
                        <div class="growth-projection">${projectionsHTML}</div>
                    </div>
                    
                    <div class="plan-card">
                        <h3>✅ Action Steps</h3>
                        <ol class="action-steps">
                            <li>Open demat account with Zerodha/Upstox</li>
                            <li>Set up auto-debit for SIP starting next month</li>
                            <li>Download Coin/Zerodha app for tracking</li>
                            <li>Review plan after 3 months</li>
                            <li>Increase investment by 10% each year</li>
                        </ol>
                    </div>
                `;
            }
        }
    }

    saveInvestmentPlan() {
        if (!this.userData || !this.aiInsights) {
            alert('Please analyze your money first');
            return;
        }
        
        const investmentData = this.calculateInvestmentMetrics();
        
        const planText = `
MoneySnap AI - Personal Investment Plan
Generated on: ${new Date().toLocaleDateString()}

📊 CURRENT SITUATION
-------------------
Monthly Income: ₹${this.formatNumber(this.userData.income)}
Fixed Costs: ₹${this.formatNumber(this.userData.fixed)}
Monthly Spending: ₹${this.formatNumber(this.userData.spending)}
Current Savings: ₹${this.formatNumber(this.userData.savings)}
Available for Investment: ₹${this.formatNumber(Math.round(investmentData.investableIncome))}

🎯 INVESTMENT PERSONALITY
------------------------
${investmentData.investPersonality}
${investmentData.personalityDesc}
Risk Tolerance: ${investmentData.riskTolerance}/100
Action Speed: ${investmentData.actionSpeed}/100

📈 6-MONTH INVESTMENT PLAN
-------------------------
Months 1-2: Build emergency fund (₹${this.formatNumber(Math.round((this.userData.fixed + this.userData.spending) / 30 * 90))})
Months 3-4: Start SIP in Index Funds (₹${this.formatNumber(Math.round(investmentData.investableIncome * 0.3 * 0.6))}/month)
Months 5-6: Add to Liquid Funds (₹${this.formatNumber(Math.round(investmentData.investableIncome * 0.3 * 0.4))}/month)

💰 EXPECTED GROWTH
-----------------
6 Months: ₹${this.formatNumber(investmentData.projections[0]?.value || 0)} (+₹${this.formatNumber(investmentData.projections[0]?.gain || 0)})
1 Year: ₹${this.formatNumber(investmentData.projections[1]?.value || 0)} (+₹${this.formatNumber(investmentData.projections[1]?.gain || 0)})
3 Years: ₹${this.formatNumber(investmentData.projections[2]?.value || 0)} (+₹${this.formatNumber(investmentData.projections[2]?.gain || 0)})

✅ ACTION STEPS
--------------
1. Open demat account with Zerodha/Upstox
2. Set up auto-debit for SIP starting next month
3. Download Coin/Zerodha app for tracking
4. Review plan after 3 months
5. Increase investment by 10% each year

💡 TIPS FOR SUCCESS
------------------
• Start small, be consistent
• Don't try to time the market
• Diversify your investments
• Review your portfolio quarterly
• Increase investments with salary hikes

---
Generated by MoneySnap AI
Your money therapist in 2 minutes
        `;
        
        // Create and download text file
        const blob = new Blob([planText], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `MoneySnap-Investment-Plan-${new Date().toISOString().split('T')[0]}.txt`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
        
        alert('📥 Investment plan downloaded! Check your downloads folder.');
    }

    shareInvestmentPlan() {
        if (!this.userData || !this.aiInsights) {
            alert('Please analyze your money first');
            return;
        }
        
        const investmentData = this.calculateInvestmentMetrics();
        const shareText = `Just got my personalized investment plan from MoneySnap AI! 
        
💰 My Investment Personality: ${investmentData.investPersonality}
🎯 Risk Tolerance: ${investmentData.riskTolerance}/100
📈 6-Month Plan: Starting with ₹${Math.round(investmentData.investableIncome * 0.3)}/month
    
Check out MoneySnap AI for your personalized money story!`;
        
        if (navigator.share) {
            navigator.share({
                title: 'My MoneySnap AI Investment Plan',
                text: shareText,
                url: window.location.href
            });
        } else {
            navigator.clipboard.writeText(shareText);
            alert('📋 Investment plan copied to clipboard! Share with your financial advisor.');
        }
    }
}

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    window.moneySnap = new MoneySnapAI();
    console.log('🚀 MoneySnap AI Ready! Business Value: Emotional clarity + Investment planning');
});