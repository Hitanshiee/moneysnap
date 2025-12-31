from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
from datetime import datetime
import random

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# ==================== WEALTH AI ENGINE ====================
class WealthAIEngine:
    def __init__(self, user_data):
        self.user = user_data
        self.blueprint = {}
        
    def calculate_wealth_score(self):
        """Calculate 0-1000 wealth building score"""
        income = self.user.get('income', 0)
        age = self.user.get('age', 30)
        investments = self.user.get('investments', 0)
        goal = self.user.get('goal', 10000000)
        experience = self.user.get('experience', 'beginner')
        risk = self.user.get('risk', 'balanced')
        
        score = 500  # Base
        
        # Income score (0-200)
        if income >= 300000: score += 200
        elif income >= 150000: score += 150
        elif income >= 75000: score += 100
        elif income >= 40000: score += 50
        else: score += 20
        
        # Age advantage (0-150)
        age_bonus = max(0, (40 - age) * 5)
        score += min(150, age_bonus)
        
        # Current investments (0-150)
        score += min(150, investments / 66666)  # ~₹1L = 1.5 points
        
        # Goal alignment (0-100)
        if goal > 0:
            progress = min(1.0, investments / goal)
            score += progress * 100
        
        # Experience bonus (0-50)
        exp_map = {'beginner': 0, 'intermediate': 25, 'advanced': 50, 'expert': 50}
        score += exp_map.get(experience, 0)
        
        # Risk appropriateness (0-50)
        risk_score = {'conservative': 30, 'balanced': 50, 'growth': 40, 'aggressive': 30}
        score += risk_score.get(risk, 30)
        
        return min(1000, int(score))
    
    def get_wealth_category(self, score):
        """Categorize wealth builder type"""
        if score >= 900: return {"name": "Elite Architect", "color": "#8B5CF6", "icon": "fas fa-crown"}
        if score >= 800: return {"name": "Advanced Builder", "color": "#10B981", "icon": "fas fa-rocket"}
        if score >= 700: return {"name": "Growth Accelerator", "color": "#3B82F6", "icon": "fas fa-chart-line"}
        if score >= 600: return {"name": "Established Builder", "color": "#F59E0B", "icon": "fas fa-building"}
        if score >= 500: return {"name": "Developing Builder", "color": "#EF4444", "icon": "fas fa-seedling"}
        return {"name": "Starting Builder", "color": "#6B7280", "icon": "fas fa-footsteps"}
    
    def build_portfolio(self):
        """Build AI-optimized portfolio"""
        risk = self.user.get('risk', 'balanced')
        age = self.user.get('age', 30)
        experience = self.user.get('experience', 'beginner')
        
        # Base portfolios
        portfolios = {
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
        }
        
        portfolio = portfolios.get(risk, portfolios['balanced'])
        
        # Age adjustment
        if age > 50:
            # More conservative for older
            portfolio['Government Bonds'] = min(50, portfolio.get('Government Bonds', 0) + 10)
            portfolio['Large Cap Equity'] = max(20, portfolio.get('Large Cap Equity', 0) - 5)
            if 'Small Cap Equity' in portfolio:
                portfolio['Small Cap Equity'] = max(0, portfolio['Small Cap Equity'] - 5)
        elif age < 30:
            # More aggressive for younger
            portfolio['Government Bonds'] = max(5, portfolio.get('Government Bonds', 0) - 10)
            portfolio['Mid Cap Equity'] = portfolio.get('Mid Cap Equity', 0) + 5
            portfolio['Small Cap Equity'] = portfolio.get('Small Cap Equity', 0) + 5
        
        # Experience adjustment
        if experience == 'beginner':
            # Simplify for beginners
            portfolio.pop('Crypto', None)
            portfolio.pop('International Equity', None)
            portfolio['Large Cap Equity'] = portfolio.get('Large Cap Equity', 0) + 15
            portfolio['Government Bonds'] = portfolio.get('Government Bonds', 0) + 5
        
        # Normalize to 100%
        total = sum(portfolio.values())
        portfolio = {k: round((v/total)*100, 1) for k, v in portfolio.items()}
        
        return portfolio
    
    def calculate_monthly_investment(self):
        """Calculate optimal monthly investment"""
        income = self.user.get('income', 0)
        expenses = self.user.get('expenses', income * 0.6) if self.user.get('expenses') else income * 0.6
        
        disposable = income - expenses
        # 50/30/20 rule: 20% for investments
        base_investment = max(5000, int(disposable * 0.2))
        
        # Goal-based adjustment
        goal = self.user.get('goal', 10000000)
        age = self.user.get('age', 30)
        current_investments = self.user.get('investments', 0)
        
        years_to_goal = max(5, 60 - age)
        monthly_needed = max(0, (goal - current_investments) / (years_to_goal * 12))
        
        # Cap at 50% of disposable
        recommended = min(base_investment, int(disposable * 0.5))
        recommended = max(recommended, int(monthly_needed))
        
        return recommended
    
    def generate_investment_plan(self, monthly_investment, portfolio):
        """Generate specific investment plan"""
        investments = []
        
        for asset, percentage in portfolio.items():
            monthly_amount = int((monthly_investment * percentage) / 100)
            if monthly_amount >= 1000:  # Only include meaningful amounts
                investments.append({
                    'asset': asset,
                    'allocation': f"{percentage}%",
                    'monthly': monthly_amount,
                    'weekly': int(monthly_amount / 4),
                    'recommendation': self.get_fund_recommendation(asset),
                    'platform': self.get_platform(asset)
                })
        
        return investments
    
    def get_fund_recommendation(self, asset):
        """Get specific fund recommendations"""
        funds = {
            'Large Cap Equity': 'NIFTY 50 Index Fund (ICICI/UTI)',
            'Mid Cap Equity': 'NIFTY Midcap 150 Index Fund',
            'Small Cap Equity': 'Small Cap Fund (Nippon/HDFC)',
            'Government Bonds': 'Sovereign Gold Bonds',
            'Corporate Bonds': 'Corporate Bond Fund',
            'Gold': 'Gold ETF (Nippon/SBI)',
            'International Equity': 'US Focused Fund',
            'Crypto': 'Bitcoin & Ethereum (via CoinDCX)'
        }
        return funds.get(asset, 'Diversified Equity Fund')
    
    def get_platform(self, asset):
        """Get platform recommendation"""
        if 'Equity' in asset or 'Bonds' in asset or 'Gold' in asset:
            return 'Zerodha Coin'
        elif 'Crypto' in asset:
            return 'CoinDCX'
        elif 'International' in asset:
            return 'Vested'
        return 'Groww'
    
    def generate_wealth_timeline(self, monthly_investment):
        """Generate wealth building timeline"""
        age = self.user.get('age', 30)
        current = self.user.get('investments', 0)
        goal = self.user.get('goal', 10000000)
        
        # Assuming 12% annual return
        annual_return = 0.12
        monthly_rate = (1 + annual_return) ** (1/12) - 1
        
        timeline = []
        total = current
        
        # Current position
        timeline.append({
            'age': age,
            'amount': current,
            'formatted': self.format_currency(current),
            'milestone': 'Current Position'
        })
        
        # Project 30 years
        for year in range(1, 31):
            # Compound monthly
            for month in range(12):
                total = total * (1 + monthly_rate) + monthly_investment
            
            # Check milestones
            milestone = ""
            milestones = [
                (1000000, 'First ₹10L'),
                (5000000, '₹50L'),
                (10000000, '₹1 Crore'),
                (25000000, '₹2.5 Crore'),
                (50000000, '₹5 Crore')
            ]
            
            for threshold, text in milestones:
                if total >= threshold and not any(text in t['milestone'] for t in timeline):
                    milestone = f"{text} at age {age + year}"
                    break
            
            if total >= goal and not any('Goal Achieved' in t['milestone'] for t in timeline):
                milestone = f"🎯 Goal Achieved: {self.format_currency(goal)}"
            
            # Add to timeline every 5 years or when milestone
            if milestone or year % 5 == 0:
                timeline.append({
                    'age': age + year,
                    'amount': int(total),
                    'formatted': self.format_currency(total),
                    'milestone': milestone
                })
            
            if total >= goal * 2:  # Stop after doubling goal
                break
        
        return timeline
    
    def format_currency(self, amount):
        """Format currency for display"""
        if amount >= 10000000:
            return f'₹{amount/10000000:.1f}Cr'
        elif amount >= 100000:
            return f'₹{amount/100000:.1f}L'
        elif amount >= 1000:
            return f'₹{amount/1000:.0f}K'
        return f'₹{int(amount)}'
    
    def generate_execution_links(self):
        """Generate one-click execution links"""
        return [
            {
                'platform': 'Zerodha',
                'action': 'Open Demat Account',
                'url': 'https://zerodha.com/open-account',
                'icon': 'fas fa-chart-line',
                'description': 'For stocks & mutual funds'
            },
            {
                'platform': 'CoinDCX',
                'action': 'Start Crypto',
                'url': 'https://coindcx.com',
                'icon': 'fas fa-coins',
                'description': 'Regulated crypto exchange'
            },
            {
                'platform': 'Groww',
                'action': 'Start Gold SIP',
                'url': 'https://groww.in/gold',
                'icon': 'fas fa-gem',
                'description': 'Digital gold investments'
            },
            {
                'platform': 'Kuvera',
                'action': 'Set Up Free SIP',
                'url': 'https://kuvera.in',
                'icon': 'fas fa-hand-holding-usd',
                'description': 'Commission-free mutual funds'
            }
        ]
    
    def generate_this_week_actions(self):
        """Generate this week's action items"""
        return [
            'Open Zerodha demat account',
            'Complete KYC for mutual funds',
            'Set up bank auto-debit mandate',
            f'Start first SIP of ₹{self.calculate_monthly_investment()//4}'
        ]
    
    def generate_blueprint(self):
        """Generate complete wealth blueprint"""
        wealth_score = self.calculate_wealth_score()
        wealth_category = self.get_wealth_category(wealth_score)
        portfolio = self.build_portfolio()
        monthly_investment = self.calculate_monthly_investment()
        investments = self.generate_investment_plan(monthly_investment, portfolio)
        timeline = self.generate_wealth_timeline(monthly_investment)
        execution_links = self.generate_execution_links()
        this_week = self.generate_this_week_actions()
        
        return {
            'wealthScore': wealth_score,
            'wealthCategory': wealth_category,
            'portfolioAllocation': portfolio,
            'monthlyInvestment': monthly_investment,
            'weeklyInvestment': monthly_investment // 4,
            'specificInvestments': investments,
            'wealthTimeline': timeline,
            'executionLinks': execution_links,
            'thisWeekActions': this_week,
            'userData': self.user,
            'generatedAt': datetime.now().isoformat(),
            'planId': f"WA-{datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
        }

# ==================== FLASK ROUTES ====================
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/blueprint.html')
def blueprint():
    return send_from_directory('.', 'blueprint.html')

@app.route('/style.css')
def serve_css():
    return send_from_directory('.', 'style.css'), 200, {'Content-Type': 'text/css'}

@app.route('/wealth-engine.js')
def serve_js():
    return send_from_directory('.', 'wealth-engine.js'), 200, {'Content-Type': 'application/javascript'}

@app.route('/api/generate-blueprint', methods=['POST'])
def generate_blueprint():
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['income', 'age', 'goal']
        for field in required:
            if not data.get(field):
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}',
                    'tip': 'Please fill all required fields to generate your wealth blueprint'
                }), 400
        
        # Create engine and generate blueprint
        engine = WealthAIEngine(data)
        blueprint = engine.generate_blueprint()
        
        return jsonify({
            'success': True,
            'blueprint': blueprint,
            'message': 'Wealth blueprint generated successfully'
        })
        
    except Exception as e:
        print(f"Error generating blueprint: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to generate blueprint',
            'fallback': get_fallback_blueprint()
        }), 500

def get_fallback_blueprint():
    """Fallback blueprint in case of errors"""
    return {
        'wealthScore': 750,
        'wealthCategory': {
            'name': 'Growth Accelerator',
            'color': '#3B82F6',
            'icon': 'fas fa-chart-line'
        },
        'portfolioAllocation': {
            'Large Cap Equity': 40,
            'Mid Cap Equity': 20,
            'Government Bonds': 25,
            'Gold': 10,
            'International Equity': 5
        },
        'monthlyInvestment': 25000,
        'weeklyInvestment': 6250,
        'specificInvestments': [
            {
                'asset': 'Large Cap Equity',
                'allocation': '40%',
                'monthly': 10000,
                'weekly': 2500,
                'recommendation': 'NIFTY 50 Index Fund',
                'platform': 'Zerodha Coin'
            }
        ],
        'wealthTimeline': [
            {'age': 30, 'amount': 500000, 'formatted': '₹5L', 'milestone': 'Current'},
            {'age': 35, 'amount': 2500000, 'formatted': '₹25L', 'milestone': ''},
            {'age': 40, 'amount': 7500000, 'formatted': '₹75L', 'milestone': ''},
            {'age': 45, 'amount': 15000000, 'formatted': '₹1.5Cr', 'milestone': '₹1 Crore'}
        ],
        'thisWeekActions': [
            'Open demat account',
            'Complete KYC',
            'Set up first SIP'
        ]
    }

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 WEALTH ARCHITECT AI - TRILLION DOLLAR BUSINESS EDITION")
    print("="*70)
    print("✅ Access: http://localhost:5001")
    print("✅ API: POST http://localhost:5001/api/generate-blueprint")
    print("✅ Features: AI Wealth Scoring • Portfolio Building • Execution Links")
    print("✅ Business Ready: Premium Design • Complete Flow • Monetization Ready")
    print("="*70 + "\n")
    
    # Clear port if needed
    os.system('pkill -f "python.*5001" 2>/dev/null || true')
    os.system('pkill -f "gunicorn.*5001" 2>/dev/null || true')
    
    app.run(host='0.0.0.0', port=5001, debug=True)









