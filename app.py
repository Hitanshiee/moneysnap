@app.route('/analyze/investment', methods=['POST'])
def analyze_investment():
    """
    Investment analysis endpoint
    Business Value: Provide personalized investment recommendations
    """
    try:
        data = request.json
        print(f"💰 Investment analysis request: {data}")
        
        required_fields = ['income', 'fixed', 'spending', 'savings']
        if not all(field in data for field in required_fields):
            return jsonify({'error': 'Missing required fields for investment analysis'}), 400
        
        income = float(data['income'])
        fixed = float(data['fixed'])
        spending = float(data['spending'])
        savings = float(data['savings'])
        
        # Calculate investment metrics
        investable_income = max(0, income - fixed - spending)
        emergency_fund_needed = (fixed + spending) / 30 * 90  # 3 months expenses
        savings_rate = (savings / income * 100) if income > 0 else 0
        
        # Determine investment personality
        investment_personality = determine_investment_personality(data)
        
        # Calculate readiness score
        readiness_score = calculate_readiness_score(
            savings, emergency_fund_needed, savings_rate
        )
        
        # Generate investment suggestions
        suggestions = generate_investment_suggestions(investable_income, savings_rate)
        
        # Calculate growth projections
        projections = calculate_growth_projections(investable_income)
        
        response = {
            'success': True,
            'investment_analysis': {
                'investable_income': round(investable_income),
                'emergency_fund_needed': round(emergency_fund_needed),
                'savings_rate': round(savings_rate, 1),
                'investment_personality': investment_personality,
                'readiness_score': round(readiness_score),
                'suggestions': suggestions,
                'projections': projections,
                'risk_assessment': assess_investment_risk(savings_rate, investable_income)
            },
            'business_metadata': {
                'analysis_type': 'investment_potential',
                'recommendation_engine': 'rule_based_smart_suggestions',
                'target': 'first_time_investors'
            }
        }
        
        return jsonify(response)
        
    except Exception as e:
        print(f"❌ Investment analysis error: {str(e)}")
        return jsonify({
            'error': 'Investment analysis failed',
            'message': str(e),
            'fallback_advice': 'Start with building a 3-month emergency fund before investing.'
        }), 500

# Helper functions for investment analysis
def determine_investment_personality(user_data):
    """Determine user's investment personality"""
    income = float(user_data.get('income', 0))
    savings = float(user_data.get('savings', 0))
    spending = float(user_data.get('spending', 0))
    
    savings_ratio = savings / income if income > 0 else 0
    spending_ratio = spending / income if income > 0 else 0
    
    if savings_ratio > 0.2:
        return {'type': 'Conservative Investor', 'emoji': '🛡️', 'description': 'Prefers safety over high returns'}
    elif savings_ratio < 0.05 and spending_ratio > 0.7:
        return {'type': 'Growth Seeker', 'emoji': '🚀', 'description': 'Willing to take risks for higher returns'}
    elif savings_ratio > 0.1 and spending_ratio < 0.5:
        return {'type': 'Balanced Investor', 'emoji': '⚖️', 'description': 'Seeks balance between growth and safety'}
    else:
        return {'type': 'Cautious Starter', 'emoji': '🧠', 'description': 'Starting small, learning as they go'}

def calculate_readiness_score(savings, emergency_needed, savings_rate):
    """Calculate investment readiness score (0-100)"""
    emergency_score = min(40, (savings / emergency_needed * 40) if emergency_needed > 0 else 0)
    savings_score = min(40, (savings_rate / 30 * 40))  # 30% savings rate is ideal
    consistency_score = 20  # Base score for taking action
    
    return min(100, emergency_score + savings_score + consistency_score)

def generate_investment_suggestions(investable_amount, savings_rate):
    """Generate personalized investment suggestions"""
    suggestions = []
    
    # Low risk option
    low_risk_amount = max(500, min(investable_amount * 0.3, 3000))
    suggestions.append({
        'risk_level': 'low',
        'title': 'Start with Safety',
        'description': f'Begin with ₹{low_risk_amount:,}/month in Liquid Funds',
        'platforms': ['Zerodha Coin', 'Paytm Money', 'Groww'],
        'expected_return': '6-8% annually',
        'liquidity': 'High (1-2 days)'
    })
    
    # Medium risk option
    medium_risk_amount = max(1000, min(investable_amount * 0.5, 5000))
    suggestions.append({
        'risk_level': 'medium',
        'title': 'Balanced Growth',
        'description': f'Invest ₹{medium_risk_amount:,}/month in Index Funds',
        'platforms': ['Zerodha', 'Upstox', 'Angel Broking'],
        'expected_return': '10-12% annually',
        'liquidity': 'Medium (3-5 days)'
    })
    
    # High risk option (only if savings rate > 10%)
    if savings_rate > 10:
        high_risk_amount = max(500, min(investable_amount * 0.2, 2000))
        suggestions.append({
            'risk_level': 'high',
            'title': 'Aggressive Growth',
            'description': f'Allocate ₹{high_risk_amount:,}/month to Equity Funds',
            'platforms': ['Smallcase', 'Kuvera', 'ETMoney'],
            'expected_return': '12-15% annually',
            'liquidity': 'Low (5-7 days)'
        })
    
    return suggestions

def calculate_growth_projections(monthly_investment):
    """Calculate future value projections"""
    monthly_invest = max(1000, monthly_investment)
    
    projections = []
    
    # 6 months projection
    six_month_value = monthly_invest * 6 * 1.02  # 4% annual return
    projections.append({
        'timeframe': '6 months',
        'amount': round(six_month_value),
        'gain': round(six_month_value - (monthly_invest * 6)),
        'monthly_investment': monthly_invest
    })
    
    # 1 year projection
    one_year_value = monthly_invest * 12 * 1.045  # 9% annual return
    projections.append({
        'timeframe': '1 year',
        'amount': round(one_year_value),
        'gain': round(one_year_value - (monthly_invest * 12)),
        'monthly_investment': monthly_invest
    })
    
    # 3 years projection
    three_year_value = monthly_invest * 36 * 1.15  # 12% annual return compounded
    projections.append({
        'timeframe': '3 years',
        'amount': round(three_year_value),
        'gain': round(three_year_value - (monthly_invest * 36)),
        'monthly_investment': monthly_invest
    })
    
    return projections

def assess_investment_risk(savings_rate, investable_income):
    """Assess investment risk profile"""
    if savings_rate > 20 and investable_income > 10000:
        return {
            'level': 'Low Risk',
            'description': 'Strong financial position allows for diversified investments',
            'color': '#10b981'
        }
    elif savings_rate > 10 and investable_income > 5000:
        return {
            'level': 'Medium Risk',
            'description': 'Moderate capacity for risk with some safety margin',
            'color': '#f59e0b'
        }
    else:
        return {
            'level': 'High Risk',
            'description': 'Focus on building emergency fund before aggressive investments',
            'color': '#ef4444'
        }