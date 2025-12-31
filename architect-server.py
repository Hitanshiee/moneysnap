from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# Business logic for Wealth Architect
class WealthArchitect:
    def __init__(self, user_data):
        self.data = user_data
        
    def generate_portfolio(self):
        # Real portfolio calculation logic
        risk = self.data.get('risk', 'balanced')
        age = self.data.get('age', 30)
        
        portfolios = {
            'conservative': {'Equity': 40, 'Debt': 50, 'Gold': 10},
            'balanced': {'Equity': 60, 'Debt': 30, 'Gold': 10},
            'growth': {'Equity': 75, 'Debt': 20, 'Gold': 5},
            'aggressive': {'Equity': 85, 'Debt': 10, 'Gold': 5}
        }
        
        portfolio = portfolios.get(risk, portfolios['balanced'])
        
        # Age-based adjustment
        if age > 50:
            portfolio['Equity'] = max(30, portfolio['Equity'] - 10)
            portfolio['Debt'] += 10
        elif age < 30:
            portfolio['Equity'] = min(90, portfolio['Equity'] + 10)
            portfolio['Debt'] = max(5, portfolio['Debt'] - 10)
        
        return portfolio
    
    def calculate_monthly_investment(self):
        income = self.data.get('income', 0)
        expenses = self.data.get('expenses', 0)
        disposable = income - expenses
        
        # Smart allocation: 30% of disposable income for investments
        return max(5000, int(disposable * 0.3))
    
    def generate_timeline(self, monthly_investment):
        goal = self.data.get('goal', 10000000)
        current = self.data.get('investments', 0)
        age = self.data.get('age', 30)
        
        # Assuming 12% annual return
        annual_return = 0.12
        monthly_return = (1 + annual_return) ** (1/12) - 1
        
        total = current
        timeline = []
        
        for year in range(30):
            for month in range(12):
                total = total * (1 + monthly_return) + monthly_investment
            
            milestones = [
                1000000,  # 10 Lakh
                5000000,  # 50 Lakh
                10000000, # 1 Crore
                25000000, # 2.5 Crore
                50000000  # 5 Crore
            ]
            
            milestone = None
            for m in milestones:
                if total >= m and not any(t.get('milestone') == m for t in timeline):
                    milestone = f"₹{m//100000} Lakh" if m < 10000000 else f"₹{m//10000000} Crore"
                    break
            
            if milestone or year % 5 == 0:
                timeline.append({
                    'age': age + year,
                    'amount': int(total),
                    'milestone': milestone
                })
            
            if total >= goal * 2:
                break
        
        return timeline

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/blueprint.html')
def blueprint():
    return send_from_directory('.', 'blueprint.html')

@app.route('/api/generate-blueprint', methods=['POST'])
def generate_blueprint():
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['income', 'age', 'expenses', 'goal', 'risk']
        for field in required:
            if not data.get(field):
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        architect = WealthArchitect(data)
        
        portfolio = architect.generate_portfolio()
        monthly_investment = architect.calculate_monthly_investment()
        timeline = architect.generate_timeline(monthly_investment)
        
        # Calculate wealth score
        wealth_score = min(1000, int(
            (data['income'] / 5000) * 0.3 +
            (max(0, 100 - data['age']) * 0.2) +
            (min(100, (data.get('investments', 0) / 100000) * 10) * 0.3) +
            (50 if data['risk'] == 'balanced' else 
             30 if data['risk'] == 'conservative' else 
             70 if data['risk'] == 'growth' else 90) * 0.2
        ))
        
        response = {
            'success': True,
            'blueprint': {
                'wealthScore': wealth_score,
                'portfolioAllocation': portfolio,
                'monthlyInvestment': monthly_investment,
                'weeklyInvestment': int(monthly_investment / 4),
                'wealthTimeline': timeline,
                'recommendations': [
                    f'Invest ₹{int(monthly_investment * 0.4)} in equity mutual funds',
                    f'Invest ₹{int(monthly_investment * 0.3)} in debt funds',
                    f'Invest ₹{int(monthly_investment * 0.1)} in gold ETF',
                    'Build emergency fund of 6 months expenses'
                ]
            }
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 WEALTH ARCHITECT AI - BUSINESS EDITION")
    print("="*60)
    print("✅ Access: http://localhost:5001")
    print("✅ API: POST http://localhost:5001/api/generate-blueprint")
    print("✅ Status: READY FOR PRODUCTION")
    print("="*60 + "\n")
    app.run(host='0.0.0.0', port=5001, debug=True)