// WEALTH ENGINE - Client-side AI for offline functionality
class WealthEngine {
    constructor(userData) {
        this.user = userData;
    }
    
    generateBlueprint() {
        const wealthScore = this.calculateWealthScore();
        const portfolio = this.buildPortfolio();
        const monthlyInvestment = this.calculateMonthlyInvestment();
        const investments = this.generateInvestmentPlan(monthlyInvestment, portfolio);
        const timeline = this.generateWealthTimeline(monthlyInvestment);
        
        return {
            wealthScore: wealthScore,
            wealthCategory: this.getWealthCategory(wealthScore),
            portfolioAllocation: portfolio,
            monthlyInvestment: monthlyInvestment,
            weeklyInvestment: Math.floor(monthlyInvestment / 4),
            specificInvestments: investments,
            wealthTimeline: timeline,
            thisWeekActions: this.generateThisWeekActions(),
            executionLinks: this.generateExecutionLinks(),
            userData: this.user
        };
    }
    
    calculateWealthScore() {
        const { income, age, investments, goal } = this.user;
        
        let score = 500;
        
        // Income score
        if (income >= 300000) score += 200;
        else if (income >= 150000) score += 150;
        else if (income >= 75000) score += 100;
        else if (income >= 40000) score += 50;
        else score += 20;
        
        // Age advantage
        score += Math.max(0, (40 - age) * 5);
        
        // Current investments
        score += Math.min(150, investments / 66666);
        
        // Goal alignment
        if (goal > 0) {
            const progress = Math.min(1.0, investments / goal);
            score += progress * 100;
        }
        
        return Math.min(1000, score);
    }
    
    getWealthCategory(score) {
        if (score >= 900) return { name: "Elite Architect", color: "#8B5CF6", icon: "fas fa-crown" };
        if (score >= 800) return { name: "Advanced Builder", color: "#10B981", icon: "fas fa-rocket" };
        if (score >= 700) return { name: "Growth Accelerator", color: "#3B82F6", icon: "fas fa-chart-line" };
        if (score >= 600) return { name: "Established Builder", color: "#F59E0B", icon: "fas fa-building" };
        if (score >= 500) return { name: "Developing Builder", color: "#EF4444", icon: "fas fa-seedling" };
        return { name: "Starting Builder", color: "#6B7280", icon: "fas fa-footsteps" };
    }
    
    buildPortfolio() {
        const { risk, age, experience } = this.user;
        
        const portfolios = {
            'conservative': {
                'Large Cap Equity': 40,
                'Government Bonds': 35,
                'Corporate Bonds': 15,
                'Gold': 10
            },
            'balanced': {
                'Large Cap Equity': 35,
                'Mid Cap Equity': 20,
                'Government Bonds': 20,
                'Corporate Bonds': 10,
                'Gold': 10,
                'International Equity': 5
            },
            'growth': {
                'Large Cap Equity': 30,
                'Mid Cap Equity': 25,
                'Small Cap Equity': 15,
                'Government Bonds': 15,
                'International Equity': 10,
                'Gold': 5
            },
            'aggressive': {
                'Mid Cap Equity': 30,
                'Small Cap Equity': 25,
                'Large Cap Equity': 20,
                'International Equity': 15,
                'Crypto': 5,
                'Government Bonds': 5
            }
        };
        
        let portfolio = portfolios[risk] || portfolios['balanced'];
        
        // Age adjustment
        if (age > 50) {
            portfolio['Government Bonds'] = (portfolio['Government Bonds'] || 0) + 10;
            portfolio['Large Cap Equity'] = Math.max(20, (portfolio['Large Cap Equity'] || 0) - 5);
        } else if (age < 30) {
            portfolio['Government Bonds'] = Math.max(5, (portfolio['Government Bonds'] || 0) - 10);
            portfolio['Mid Cap Equity'] = (portfolio['Mid Cap Equity'] || 0) + 5;
        }
        
        // Normalize
        const total = Object.values(portfolio).reduce((a, b) => a + b, 0);
        Object.keys(portfolio).forEach(key => {
            portfolio[key] = Math.round((portfolio[key] / total) * 100);
        });
        
        return portfolio;
    }
    
    calculateMonthlyInvestment() {
        const income = this.user.income || 0;
        const expenses = income * 0.6; // Estimate
        const disposable = income - expenses;
        
        const base = Math.max(5000, Math.floor(disposable * 0.2));
        const cap = Math.floor(disposable * 0.5);
        
        return Math.min(base, cap);
    }
    
    generateInvestmentPlan(monthly, portfolio) {
        const investments = [];
        
        for (const [asset, percentage] of Object.entries(portfolio)) {
            const monthlyAmount = Math.floor((monthly * percentage) / 100);
            if (monthlyAmount >= 1000) {
                investments.push({
                    asset,
                    allocation: `${percentage}%`,
                    monthly: monthlyAmount,
                    weekly: Math.floor(monthlyAmount / 4),
                    recommendation: this.getFundRecommendation(asset),
                    platform: this.getPlatform(asset)
                });
            }
        }
        
        return investments;
    }
    
    getFundRecommendation(asset) {
        const funds = {
            'Large Cap Equity': 'NIFTY 50 Index Fund',
            'Mid Cap Equity': 'NIFTY Midcap 150 Index Fund',
            'Small Cap Equity': 'Small Cap Mutual Fund',
            'Government Bonds': 'Sovereign Gold Bonds',
            'Corporate Bonds': 'Corporate Bond Fund',
            'Gold': 'Gold ETF',
            'International Equity': 'US Focused Fund',
            'Crypto': 'Bitcoin & Ethereum'
        };
        return funds[asset] || 'Diversified Equity Fund';
    }
    
    getPlatform(asset) {
        if (asset.includes('Equity') || asset.includes('Bonds') || asset.includes('Gold')) {
            return 'Zerodha Coin';
        } else if (asset === 'Crypto') {
            return 'CoinDCX';
        }
        return 'Groww';
    }
    
    generateWealthTimeline(monthly) {
        const age = this.user.age || 30;
        const current = this.user.investments || 0;
        const goal = this.user.goal || 10000000;
        
        const annualReturn = 0.12;
        const monthlyRate = Math.pow(1 + annualReturn, 1/12) - 1;
        
        const timeline = [];
        let total = current;
        
        // Current
        timeline.push({
            age: age,
            amount: current,
            formatted: this.formatCurrency(current),
            milestone: 'Current Position'
        });
        
        // Project 30 years
        for (let year = 1; year <= 30; year++) {
            for (let month = 0; month < 12; month++) {
                total = total * (1 + monthlyRate) + monthly;
            }
            
            let milestone = "";
            const milestones = [
                [1000000, 'First ₹10L'],
                [5000000, '₹50L'],
                [10000000, '₹1 Crore'],
                [25000000, '₹2.5 Crore']
            ];
            
            for (const [threshold, text] of milestones) {
                if (total >= threshold && !timeline.some(t => t.milestone.includes(text))) {
                    milestone = `${text} at age ${age + year}`;
                    break;
                }
            }
            
            if (total >= goal && !timeline.some(t => t.milestone.includes('Goal Achieved'))) {
                milestone = `🎯 Goal Achieved: ${this.formatCurrency(goal)}`;
            }
            
            if (milestone || year % 5 === 0) {
                timeline.push({
                    age: age + year,
                    amount: Math.floor(total),
                    formatted: this.formatCurrency(total),
                    milestone: milestone
                });
            }
            
            if (total >= goal * 2) break;
        }
        
        return timeline;
    }
    
    formatCurrency(amount) {
        if (amount >= 10000000) return `₹${(amount/10000000).toFixed(1)}Cr`;
        if (amount >= 100000) return `₹${(amount/100000).toFixed(1)}L`;
        if (amount >= 1000) return `₹${(amount/1000).toFixed(0)}K`;
        return `₹${Math.floor(amount)}`;
    }
    
    generateThisWeekActions() {
        return [
            'Open Zerodha demat account',
            'Complete KYC for mutual funds',
            'Set up bank auto-debit mandate',
            `Start first SIP of ₹${Math.floor(this.calculateMonthlyInvestment() / 4)}`
        ];
    }
    
    generateExecutionLinks() {
        return [
            {
                platform: 'Zerodha',
                action: 'Open Demat Account',
                url: 'https://zerodha.com/open-account',
                icon: 'fas fa-chart-line',
                description: 'For stocks & mutual funds'
            },
            {
                platform: 'CoinDCX',
                action: 'Start Crypto',
                url: 'https://coindcx.com',
                icon: 'fas fa-coins',
                description: 'Regulated crypto exchange'
            },
            {
                platform: 'Groww',
                action: 'Start Gold SIP',
                url: 'https://groww.in/gold',
                icon: 'fas fa-gem',
                description: 'Digital gold investments'
            }
        ];
    }
}

// Make available globally
if (typeof window !== 'undefined') {
    window.WealthEngine = WealthEngine;
}