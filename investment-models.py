"""
WEALTH ARCHITECT AI - Investment Models Engine
Advanced AI algorithms for portfolio optimization and investment strategy
"""

import math
import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import random

class InvestmentModels:
    """
    AI-powered investment strategy models
    Combines Modern Portfolio Theory, Risk Parity, and Behavioral Finance
    """
    
    def __init__(self, user_profile: Dict):
        """
        Initialize with user profile
        """
        self.profile = user_profile
        self.age = user_profile.get('age', 30)
        self.risk_profile = user_profile.get('risk', 'balanced')
        self.experience = user_profile.get('experience', 'beginner')
        self.goal = user_profile.get('goal', 10000000)
        self.income = user_profile.get('income', 0)
        self.investments = user_profile.get('investments', 0)
        
    # ==================== CORE INVESTMENT MODELS ====================
    
    def modern_portfolio_theory(self) -> Dict:
        """
        Modern Portfolio Theory (MPT) Optimization
        Maximize returns for given risk level
        """
        risk_levels = {
            'conservative': 0.08,   # Expected return 8%
            'balanced': 0.12,        # Expected return 12%
            'growth': 0.15,          # Expected return 15%
            'aggressive': 0.18       # Expected return 18%
        }
        
        target_return = risk_levels.get(self.risk_profile, 0.12)
        
        # Asset classes with historical data (return, volatility, correlation matrix)
        assets = {
            'Large Cap Equity': {'return': 0.14, 'volatility': 0.18},
            'Mid Cap Equity': {'return': 0.16, 'volatility': 0.22},
            'Small Cap Equity': {'return': 0.18, 'volatility': 0.28},
            'Government Bonds': {'return': 0.07, 'volatility': 0.08},
            'Corporate Bonds': {'return': 0.085, 'volatility': 0.10},
            'Gold': {'return': 0.09, 'volatility': 0.15},
            'International Equity': {'return': 0.13, 'volatility': 0.20},
            'Real Estate (REITs)': {'return': 0.11, 'volatility': 0.16},
            'Cash/Liquid': {'return': 0.05, 'volatility': 0.02}
        }
        
        # Age-based adjustment
        age_factor = max(0.5, 1.0 - (self.age - 25) * 0.01)
        
        # Experience adjustment
        if self.experience == 'beginner':
            # Reduce complexity and volatility
            assets['Small Cap Equity']['weight'] = 0.05
            assets['Mid Cap Equity']['weight'] = 0.15
            assets['Large Cap Equity']['weight'] = 0.40
            assets['Government Bonds']['weight'] = 0.25
            assets['Gold']['weight'] = 0.10
            assets['International Equity']['weight'] = 0.05
        elif self.experience == 'intermediate':
            # Balanced approach
            assets['Small Cap Equity']['weight'] = 0.10
            assets['Mid Cap Equity']['weight'] = 0.20
            assets['Large Cap Equity']['weight'] = 0.35
            assets['Government Bonds']['weight'] = 0.20
            assets['Gold']['weight'] = 0.05
            assets['International Equity']['weight'] = 0.10
        else:  # advanced
            # Growth oriented
            assets['Small Cap Equity']['weight'] = 0.15
            assets['Mid Cap Equity']['weight'] = 0.25
            assets['Large Cap Equity']['weight'] = 0.30
            assets['Government Bonds']['weight'] = 0.15
            assets['Gold']['weight'] = 0.05
            assets['International Equity']['weight'] = 0.10
        
        # Risk profile adjustment
        if self.risk_profile == 'conservative':
            assets['Government Bonds']['weight'] += 0.15
            assets['Large Cap Equity']['weight'] -= 0.10
            assets['Small Cap Equity']['weight'] = max(0, assets['Small Cap Equity']['weight'] - 0.05)
        elif self.risk_profile == 'growth':
            assets['Small Cap Equity']['weight'] += 0.05
            assets['Mid Cap Equity']['weight'] += 0.05
            assets['Government Bonds']['weight'] -= 0.10
        elif self.risk_profile == 'aggressive':
            assets['Small Cap Equity']['weight'] += 0.10
            assets['Mid Cap Equity']['weight'] += 0.05
            assets['Government Bonds']['weight'] -= 0.15
        
        # Age-based adjustment
        if self.age > 50:
            assets['Government Bonds']['weight'] += 0.10
            assets['Small Cap Equity']['weight'] = max(0, assets['Small Cap Equity']['weight'] - 0.10)
        elif self.age < 30:
            assets['Small Cap Equity']['weight'] += 0.05
            assets['Mid Cap Equity']['weight'] += 0.05
            assets['Government Bonds']['weight'] -= 0.10
        
        # Normalize weights to 100%
        total_weight = sum(asset['weight'] for asset in assets.values())
        for asset in assets.values():
            asset['weight'] = round((asset['weight'] / total_weight) * 100, 1)
        
        # Calculate portfolio metrics
        portfolio_return = sum(asset['return'] * (asset['weight'] / 100) for asset in assets.values())
        portfolio_volatility = self._calculate_portfolio_volatility(assets)
        sharpe_ratio = (portfolio_return - 0.05) / portfolio_volatility  # Assuming 5% risk-free rate
        
        return {
            'strategy': 'Modern Portfolio Theory',
            'assets': {name: asset['weight'] for name, asset in assets.items() if asset['weight'] > 0},
            'metrics': {
                'expected_return': round(portfolio_return * 100, 2),
                'expected_volatility': round(portfolio_volatility * 100, 2),
                'sharpe_ratio': round(sharpe_ratio, 2),
                'risk_adjusted_return': round(sharpe_ratio * 100, 2)
            }
        }
    
    def _calculate_portfolio_volatility(self, assets: Dict) -> float:
        """
        Calculate portfolio volatility using simplified correlation matrix
        """
        # Simplified correlation assumptions
        correlations = {
            ('Large Cap Equity', 'Mid Cap Equity'): 0.8,
            ('Large Cap Equity', 'Small Cap Equity'): 0.7,
            ('Large Cap Equity', 'Government Bonds'): 0.1,
            ('Large Cap Equity', 'Gold'): -0.1,
            ('Government Bonds', 'Gold'): 0.2,
        }
        
        volatility = 0
        asset_list = list(assets.items())
        
        for i, (name1, data1) in enumerate(asset_list):
            weight1 = data1['weight'] / 100
            vol1 = data1['volatility']
            
            for j, (name2, data2) in enumerate(asset_list):
                weight2 = data2['weight'] / 100
                vol2 = data2['volatility']
                
                # Get correlation
                if name1 == name2:
                    corr = 1.0
                else:
                    corr = correlations.get((name1, name2), correlations.get((name2, name1), 0.5))
                
                volatility += weight1 * weight2 * vol1 * vol2 * corr
        
        return math.sqrt(volatility)
    
    def risk_parity_model(self) -> Dict:
        """
        Risk Parity Allocation
        Equal risk contribution from each asset class
        """
        # Define assets with risk contributions
        assets = {
            'Large Cap Equity': {'volatility': 0.18, 'weight': 25},
            'Government Bonds': {'volatility': 0.08, 'weight': 25},
            'Gold': {'volatility': 0.15, 'weight': 20},
            'Real Estate (REITs)': {'volatility': 0.16, 'weight': 15},
            'International Equity': {'volatility': 0.20, 'weight': 15}
        }
        
        # Adjust based on risk profile
        if self.risk_profile == 'conservative':
            assets['Government Bonds']['weight'] += 10
            assets['Large Cap Equity']['weight'] -= 5
            assets['International Equity']['weight'] -= 5
        elif self.risk_profile == 'growth':
            assets['Large Cap Equity']['weight'] += 5
            assets['International Equity']['weight'] += 5
            assets['Government Bonds']['weight'] -= 10
        
        # Age adjustment
        if self.age > 50:
            assets['Government Bonds']['weight'] += 10
            assets['Large Cap Equity']['weight'] -= 10
        elif self.age < 30:
            assets['Large Cap Equity']['weight'] += 5
            assets['Government Bonds']['weight'] -= 5
        
        # Normalize
        total = sum(asset['weight'] for asset in assets.values())
        for asset in assets.values():
            asset['weight'] = round((asset['weight'] / total) * 100, 1)
        
        # Calculate risk contributions
        risk_contributions = {}
        total_risk = 0
        
        for name, data in assets.items():
            risk_contrib = (data['weight'] / 100) * data['volatility']
            risk_contributions[name] = risk_contrib
            total_risk += risk_contrib
        
        # Normalize risk contributions
        for name in risk_contributions:
            risk_contributions[name] = round((risk_contributions[name] / total_risk) * 100, 1)
        
        return {
            'strategy': 'Risk Parity',
            'assets': {name: asset['weight'] for name, asset in assets.items()},
            'risk_contributions': risk_contributions,
            'metrics': {
                'portfolio_volatility': round(total_risk * 100, 2),
                'risk_balanced_score': round(min(risk_contributions.values()) / max(risk_contributions.values()) * 100, 1)
            }
        }
    
    def goal_based_investing(self) -> Dict:
        """
        Goal-Based Investing Strategy
        Align investments with specific financial goals
        """
        goal_amount = self.goal
        current_investments = self.investments
        monthly_income = self.income
        
        # Calculate time horizon based on age
        retirement_age = 60
        years_to_goal = max(5, retirement_age - self.age)
        
        # Required rate of return
        required_return = self._calculate_required_return(
            goal_amount, current_investments, years_to_goal, monthly_income
        )
        
        # Asset allocation based on required return
        if required_return <= 0.08:
            allocation = {
                'Large Cap Equity': 30,
                'Government Bonds': 50,
                'Gold': 10,
                'Corporate Bonds': 10
            }
            strategy_name = "Conservative Goal Strategy"
        elif required_return <= 0.12:
            allocation = {
                'Large Cap Equity': 50,
                'Mid Cap Equity': 15,
                'Government Bonds': 25,
                'Gold': 10
            }
            strategy_name = "Balanced Goal Strategy"
        elif required_return <= 0.16:
            allocation = {
                'Large Cap Equity': 40,
                'Mid Cap Equity': 25,
                'Small Cap Equity': 10,
                'International Equity': 15,
                'Government Bonds': 10
            }
            strategy_name = "Growth Goal Strategy"
        else:
            allocation = {
                'Mid Cap Equity': 35,
                'Small Cap Equity': 25,
                'Large Cap Equity': 20,
                'International Equity': 15,
                'Crypto': 5
            }
            strategy_name = "Aggressive Goal Strategy"
        
        # Monthly investment needed
        monthly_needed = self._calculate_monthly_investment(
            goal_amount, current_investments, years_to_goal, required_return
        )
        
        return {
            'strategy': strategy_name,
            'assets': allocation,
            'goal_metrics': {
                'goal_amount': goal_amount,
                'years_to_goal': years_to_goal,
                'required_return_pct': round(required_return * 100, 2),
                'monthly_investment_needed': round(monthly_needed),
                'achievement_probability': self._calculate_success_probability(required_return, years_to_goal)
            }
        }
    
    def _calculate_required_return(self, goal: float, current: float, years: int, monthly_income: float) -> float:
        """
        Calculate required annual return to achieve goal
        """
        if current >= goal:
            return 0.05  # Conservative return if goal already met
        
        # Assume 30% of disposable income can be invested
        disposable = monthly_income * 0.7 if monthly_income > 0 else 0
        monthly_investment = disposable * 0.3
        
        # Future value calculation
        months = years * 12
        
        # Solve for required return using iterative approximation
        for rate in [0.06, 0.08, 0.10, 0.12, 0.14, 0.16, 0.18, 0.20]:
            monthly_rate = rate / 12
            future_value = current * ((1 + monthly_rate) ** months)
            future_value += monthly_investment * (((1 + monthly_rate) ** months) - 1) / monthly_rate
            
            if future_value >= goal:
                return rate
        
        return 0.20  # Maximum reasonable return
    
    def _calculate_monthly_investment(self, goal: float, current: float, years: int, rate: float) -> float:
        """
        Calculate monthly investment needed
        """
        months = years * 12
        monthly_rate = rate / 12
        
        # Future value of current investments
        future_current = current * ((1 + monthly_rate) ** months)
        
        # Remaining amount needed
        remaining = max(0, goal - future_current)
        
        if remaining <= 0:
            return 0
        
        # Monthly investment needed
        monthly_needed = remaining * monthly_rate / (((1 + monthly_rate) ** months) - 1)
        
        return monthly_needed
    
    def _calculate_success_probability(self, required_return: float, years: int) -> float:
        """
        Calculate probability of achieving required return
        Based on historical market performance
        """
        # Historical probabilities (simplified)
        if required_return <= 0.08:
            probability = 85
        elif required_return <= 0.12:
            probability = 70
        elif required_return <= 0.15:
            probability = 55
        elif required_return <= 0.18:
            probability = 40
        else:
            probability = 25
        
        # Adjust for time horizon (longer horizon = higher probability)
        time_adjustment = min(30, years * 1.5)
        probability = min(95, probability + time_adjustment)
        
        return round(probability, 1)
    
    def factor_investing_model(self) -> Dict:
        """
        Factor-Based Investing Strategy
        Based on Fama-French factors and modern anomalies
        """
        factors = {
            'Market': {'weight': 40, 'description': 'Overall market exposure'},
            'Value': {'weight': 15, 'description': 'Undervalued companies'},
            'Size': {'weight': 15, 'description': 'Small company premium'},
            'Momentum': {'weight': 10, 'description': 'Trend continuation'},
            'Quality': {'weight': 10, 'description': 'High quality companies'},
            'Low Volatility': {'weight': 10, 'description': 'Reduced risk'}
        }
        
        # Risk profile adjustments
        if self.risk_profile == 'conservative':
            factors['Low Volatility']['weight'] += 10
            factors['Market']['weight'] -= 5
            factors['Size']['weight'] -= 5
        elif self.risk_profile == 'aggressive':
            factors['Size']['weight'] += 10
            factors['Momentum']['weight'] += 5
            factors['Low Volatility']['weight'] -= 15
        
        # Implementation vehicles
        implementation = {
            'NIFTY 50 Index Fund': {'covers': ['Market'], 'weight': 40},
            'Value Index Fund': {'covers': ['Value'], 'weight': 15},
            'Small Cap Fund': {'covers': ['Size'], 'weight': 15},
            'Momentum Strategy ETF': {'covers': ['Momentum'], 'weight': 10},
            'Quality Factor Fund': {'covers': ['Quality'], 'weight': 10},
            'Low Volatility ETF': {'covers': ['Low Volatility'], 'weight': 10}
        }
        
        # Historical factor performance
        factor_performance = {
            'Market': {'return': 0.12, 'risk': 0.18},
            'Value': {'return': 0.14, 'risk': 0.20},
            'Size': {'return': 0.16, 'risk': 0.25},
            'Momentum': {'return': 0.13, 'risk': 0.22},
            'Quality': {'return': 0.11, 'risk': 0.16},
            'Low Volatility': {'return': 0.10, 'risk': 0.12}
        }
        
        # Calculate expected portfolio metrics
        total_return = 0
        total_risk = 0
        
        for factor, data in factor_performance.items():
            weight = factors[factor]['weight'] / 100
            total_return += data['return'] * weight
            total_risk += data['risk'] * weight
        
        diversification_benefit = self._calculate_diversification_score(factors)
        
        return {
            'strategy': 'Factor Investing',
            'factors': factors,
            'implementation': implementation,
            'metrics': {
                'expected_return_pct': round(total_return * 100, 2),
                'expected_risk_pct': round(total_risk * 100, 2),
                'diversification_score': round(diversification_benefit, 1),
                'factor_exposure': round(sum(factors[f]['weight'] for f in factors if f != 'Market'), 1)
            }
        }
    
    def _calculate_diversification_score(self, factors: Dict) -> float:
        """
        Calculate diversification benefit score (0-100)
        """
        # Simplified diversification metric
        weights = [data['weight'] for data in factors.values()]
        
        if not weights:
            return 0
        
        # Herfindahl-Hirschman Index (HHI) for concentration
        hhi = sum((w / 100) ** 2 for w in weights)
        
        # Convert to diversification score (0-100)
        # Lower HHI = better diversification
        diversification = max(0, 100 - (hhi * 10000))
        
        return diversification
    
    def lifecycle_investing(self) -> Dict:
        """
        Lifecycle Investing Strategy
        Adjusts allocation based on age and life stage
        """
        # Define life stages
        if self.age < 30:
            stage = 'Accumulation'
            equity_target = 80
            glide_path = -0.5  # Annual reduction in equity %
        elif self.age < 45:
            stage = 'Growth'
            equity_target = 70
            glide_path = -1.0
        elif self.age < 60:
            stage = 'Consolidation'
            equity_target = 50
            glide_path = -1.5
        else:
            stage = 'Distribution'
            equity_target = 30
            glide_path = 0
        
        # Years to retirement
        years_to_retirement = max(0, 60 - self.age)
        
        # Current allocation glide path
        current_equity = equity_target
        if years_to_retirement > 0:
            current_equity = min(90, equity_target + (glide_path * years_to_retirement))
        
        # Build allocation
        allocation = {
            'Equity': {
                'Large Cap': round(current_equity * 0.5, 1),
                'Mid Cap': round(current_equity * 0.3, 1),
                'Small Cap': round(current_equity * 0.2, 1)
            },
            'Fixed Income': {
                'Government Bonds': round((100 - current_equity) * 0.6, 1),
                'Corporate Bonds': round((100 - current_equity) * 0.4, 1)
            }
        }
        
        # Expected glide path
        glide_path_projection = []
        for year in range(0, years_to_retirement + 1, 5):
            equity_at_year = min(90, equity_target + (glide_path * (years_to_retirement - year)))
            glide_path_projection.append({
                'age': self.age + year,
                'equity_allocation': round(equity_at_year, 1),
                'fixed_income': round(100 - equity_at_year, 1)
            })
        
        return {
            'strategy': f'Lifecycle Investing ({stage} Phase)',
            'life_stage': stage,
            'current_allocation': allocation,
            'glide_path': {
                'current_equity': current_equity,
                'target_equity': equity_target,
                'annual_change': glide_path,
                'projection': glide_path_projection
            },
            'recommendations': self._get_lifecycle_recommendations(stage)
        }
    
    def _get_lifecycle_recommendations(self, stage: str) -> List[str]:
        """
        Get stage-specific recommendations
        """
        recommendations = {
            'Accumulation': [
                "Maximize equity exposure for growth",
                "Start SIP in diversified equity funds",
                "Build emergency fund of 3-6 months expenses",
                "Consider term insurance for protection"
            ],
            'Growth': [
                "Continue systematic investing",
                "Start tax-efficient investments (ELSS)",
                "Diversify into international markets",
                "Review and rebalance portfolio annually"
            ],
            'Consolidation': [
                "Gradually reduce equity exposure",
                "Increase allocation to debt instruments",
                "Consider real estate for stability",
                "Plan for healthcare costs"
            ],
            'Distribution': [
                "Focus on capital preservation",
                "Generate regular income from portfolio",
                "Consider annuities for guaranteed income",
                "Estate planning and will preparation"
            ]
        }
        
        return recommendations.get(stage, [])
    
    def tax_efficient_investing(self) -> Dict:
        """
        Tax-Efficient Investment Strategy for Indian investors
        """
        # Tax slabs (simplified)
        income = self.income * 12  # Annual income
        
        if income <= 700000:
            tax_slab = '30% rebate (New Tax Regime)'
            effective_tax_rate = 0.05
        elif income <= 1000000:
            tax_slab = '20%'
            effective_tax_rate = 0.10
        else:
            tax_slab = '30%'
            effective_tax_rate = 0.20
        
        # Tax-efficient instruments
        tax_instruments = {
            'ELSS Funds': {
                'tax_benefit': '80C deduction (₹1.5L)',
                'lockin': '3 years',
                'returns': 'Equity-linked (12-15%)',
                'weight': 30
            },
            'PPF': {
                'tax_benefit': 'EEE (Exempt-Exempt-Exempt)',
                'lockin': '15 years',
                'returns': 'Fixed (7-8%)',
                'weight': 20
            },
            'NPS': {
                'tax_benefit': '80CCD(1B) + 80C',
                'lockin': 'Till 60 years',
                'returns': 'Market-linked',
                'weight': 15
            },
            'Tax-Free Bonds': {
                'tax_benefit': 'Interest tax-free',
                'lockin': '10+ years',
                'returns': 'Fixed (6-7%)',
                'weight': 15
            },
            'Equity Holdings (>1 year)': {
                'tax_benefit': 'LTCG ₹1L exemption',
                'lockin': '1 year',
                'returns': 'Market-linked',
                'weight': 20
            }
        }
        
        # Calculate tax savings
        annual_tax_saving = min(150000, income * 0.3)  # Max 80C benefit
        tax_saved = annual_tax_saving * effective_tax_rate
        
        # Investment allocation
        allocation = {}
        for instrument, data in tax_instruments.items():
            allocation[instrument] = data['weight']
        
        # Tax-efficient withdrawal strategy
        withdrawal_strategy = [
            "Use ELSS after 3 years for medium-term goals",
            "PPF for long-term secure corpus",
            "NPS for retirement corpus",
            "Hold equity investments for >1 year for LTCG benefits"
        ]
        
        return {
            'strategy': 'Tax-Efficient Investing',
            'tax_profile': {
                'annual_income': income,
                'tax_slab': tax_slab,
                'effective_tax_rate': round(effective_tax_rate * 100, 1),
                'potential_annual_tax_saving': round(tax_saved)
            },
            'tax_instruments': tax_instruments,
            'allocation': allocation,
            'withdrawal_strategy': withdrawal_strategy,
            'recommendations': [
                f"Invest ₹{min(150000, int(income * 0.3))} in 80C instruments",
                "Use ELSS for equity exposure with tax benefit",
                "Consider NPS for additional ₹50K deduction",
                "Plan withdrawals to minimize tax liability"
            ]
        }
    
    # ==================== COMPREHENSIVE MODEL SELECTOR ====================
    
    def get_optimal_strategy(self) -> Dict:
        """
        Select and combine optimal investment strategies based on user profile
        Returns comprehensive investment plan
        """
        # Run all models
        mpt_result = self.modern_portfolio_theory()
        risk_parity_result = self.risk_parity_model()
        goal_result = self.goal_based_investing()
        factor_result = self.factor_investing_model()
        lifecycle_result = self.lifecycle_investing()
        tax_result = self.tax_efficient_investing()
        
        # Score each strategy
        strategies = {
            'MPT': {
                'result': mpt_result,
                'score': self._score_strategy(mpt_result, 'diversification')
            },
            'Risk Parity': {
                'result': risk_parity_result,
                'score': self._score_strategy(risk_parity_result, 'risk_balance')
            },
            'Goal-Based': {
                'result': goal_result,
                'score': self._score_strategy(goal_result, 'goal_alignment')
            },
            'Factor Investing': {
                'result': factor_result,
                'score': self._score_strategy(factor_result, 'sophistication')
            },
            'Lifecycle': {
                'result': lifecycle_result,
                'score': self._score_strategy(lifecycle_result, 'life_stage')
            },
            'Tax Efficient': {
                'result': tax_result,
                'score': self._score_strategy(tax_result, 'tax_efficiency')
            }
        }
        
        # Select primary strategy based on highest score
        primary_strategy = max(strategies.items(), key=lambda x: x[1]['score'])
        
        # Create hybrid allocation (weighted average of top 3 strategies)
        top_strategies = sorted(strategies.items(), key=lambda x: x[1]['score'], reverse=True)[:3]
        
        hybrid_allocation = {}
        total_weight = 0
        
        for i, (name, data) in enumerate(top_strategies):
            weight = 3 - i  # 3 for 1st, 2 for 2nd, 1 for 3rd
            
            if 'assets' in data['result']:
                for asset, alloc in data['result']['assets'].items():
                    hybrid_allocation[asset] = hybrid_allocation.get(asset, 0) + (alloc * weight)
                    total_weight += weight
        
        # Normalize hybrid allocation
        if total_weight > 0:
            for asset in hybrid_allocation:
                hybrid_allocation[asset] = round(hybrid_allocation[asset] / total_weight, 1)
        
        # Generate comprehensive plan
        comprehensive_plan = {
            'user_profile': self.profile,
            'primary_strategy': {
                'name': primary_strategy[0],
                'details': primary_strategy[1]['result']
            },
            'hybrid_allocation': hybrid_allocation,
            'all_strategies': {name: data['result'] for name, data in strategies.items()},
            'recommended_actions': self._generate_action_plan(),
            'risk_assessment': self._assess_risk_tolerance(),
            'monitoring_plan': self._create_monitoring_plan()
        }
        
        return comprehensive_plan
    
    def _score_strategy(self, strategy_result: Dict, strategy_type: str) -> float:
        """
        Score a strategy based on user profile fit
        """
        score = 50  # Base score
        
        # Risk profile matching
        risk_match = {
            'conservative': 30,
            'balanced': 60,
            'growth': 80,
            'aggressive': 90
        }
        
        score += risk_match.get(self.risk_profile, 50) * 0.3
        
        # Age appropriateness
        if self.age < 35:
            age_score = 80 if 'growth' in strategy_type.lower() or 'equity' in str(strategy_result).lower() else 40
        elif self.age < 50:
            age_score = 70 if 'balanced' in strategy_type.lower() else 50
        else:
            age_score = 80 if 'conservative' in strategy_type.lower() or 'income' in str(strategy_result).lower() else 40
        
        score += age_score * 0.3
        
        # Experience level
        if self.experience == 'beginner':
            exp_score = 90 if 'simple' in str(strategy_result).lower() or 'basic' in str(strategy_result).lower() else 40
        elif self.experience == 'intermediate':
            exp_score = 70
        else:
            exp_score = 90 if 'advanced' in str(strategy_result).lower() or 'factor' in str(strategy_result).lower() else 50
        
        score += exp_score * 0.2
        
        # Goal alignment
        if 'goal' in str(strategy_result).lower():
            score += 20
        
        return min(100, score)
    
    def _generate_action_plan(self) -> List[Dict]:
        """
        Generate specific action items
        """
        actions = []
        
        # Immediate actions (Week 1)
        actions.append({
            'timeframe': 'This Week',
            'actions': [
                'Open demat and trading account with Zerodha/Upstox',
                'Complete KYC for mutual fund investments',
                'Set up bank mandate for auto-debit',
                'Start emergency fund with 1 month expenses'
            ]
        })
        
        # Short-term actions (Month 1)
        month_actions = [
            'Set up SIP for recommended allocation',
            'Invest in ELSS for tax saving',
            'Review and consolidate existing investments',
            'Set up portfolio tracking spreadsheet or app'
        ]
        
        if self.experience == 'beginner':
            month_actions.append('Complete basic investing course (free on YouTube)')
        
        actions.append({
            'timeframe': 'This Month',
            'actions': month_actions
        })
        
        # Medium-term actions (Quarter 1)
        actions.append({
            'timeframe': 'This Quarter',
            'actions': [
                'First portfolio review and rebalancing',
                'Increase SIP amount by 10% if possible',
                'Start NPS account for additional tax benefit',
                'Set annual investment goals'
            ]
        })
        
        return actions
    
    def _assess_risk_tolerance(self) -> Dict:
        """
        Comprehensive risk assessment
        """
        # Financial capacity for risk
        emergency_fund_ratio = min(1.0, (self.income * 3) / (self.profile.get('expenses', self.income * 0.6) * 6))
        debt_to_income = 0.3  # Placeholder - would need debt data
        
        capacity_score = min(100, 
            (emergency_fund_ratio * 40) + 
            ((1 - debt_to_income) * 30) +
            (min(1.0, self.investments / (self.income * 12)) * 30)
        )
        
        # Willingness for risk (based on profile)
        willingness_map = {
            'conservative': 30,
            'balanced': 60,
            'growth': 75,
            'aggressive': 90
        }
        willingness_score = willingness_map.get(self.risk_profile, 50)
        
        # Required risk (for goals)
        years_to_retirement = max(5, 60 - self.age)
        required_return = self._calculate_required_return(
            self.goal, self.investments, years_to_retirement, self.income
        )
        
        required_risk_score = min(100, required_return * 500)  # Convert to score
        
        # Overall risk tolerance
        overall_tolerance = (capacity_score * 0.4 + willingness_score * 0.3 + required_risk_score * 0.3)
        
        return {
            'capacity_score': round(capacity_score),
            'willingness_score': round(willingness_score),
            'required_risk_score': round(required_risk_score),
            'overall_tolerance': round(overall_tolerance),
            'recommended_risk_level': self._get_risk_level_from_score(overall_tolerance),
            'assessment': self._get_risk_assessment_text(overall_tolerance)
        }
    
    def _get_risk_level_from_score(self, score: float) -> str:
        if score >= 80:
            return 'Aggressive'
        elif score >= 65:
            return 'Growth'
        elif score >= 50:
            return 'Balanced'
        else:
            return 'Conservative'
    
    def _get_risk_assessment_text(self, score: float) -> str:
        if score >= 80:
            return "You have high risk tolerance. Can consider aggressive growth strategies with higher equity exposure."
        elif score >= 65:
            return "Moderate-high risk tolerance. Balanced growth strategies with 60-70% equity recommended."
        elif score >= 50:
            return "Moderate risk tolerance. Balanced portfolio with 50-60% equity appropriate."
        else:
            return "Conservative risk tolerance. Focus on capital preservation with 30-40% equity exposure."
    
    def _create_monitoring_plan(self) -> Dict:
        """
        Create portfolio monitoring and rebalancing plan
        """
        return {
            'review_frequency': 'Monthly' if self.experience == 'advanced' else 'Quarterly',
            'rebalancing_bands': '5% deviation triggers rebalance',
            'key_metrics_to_track': [
                'Portfolio vs benchmark returns',
                'Asset allocation drift',
                'Expense ratios',
                'Tax implications',
                'Goal progress'
            ],
            'rebalancing_strategy': 'Bring allocation back to target percentages',
            'tax_considerations': 'Use dividends and new money for rebalancing to minimize taxes'
        }
    
    # ==================== API ENDPOINTS ====================
    
    def get_portfolio_recommendation(self) -> Dict:
        """
        Main API endpoint - Get comprehensive portfolio recommendation
        """
        comprehensive = self.get_optimal_strategy()
        
        # Simplify for frontend display
        simplified = {
            'wealth_score': self._calculate_wealth_score(),
            'portfolio_allocation': comprehensive['hybrid_allocation'],
            'monthly_investment': self._calculate_recommended_monthly_investment(),
            'primary_strategy': comprehensive['primary_strategy']['name'],
            'timeline': self._generate_investment_timeline(),
            'immediate_actions': comprehensive['recommended_actions'][0]['actions'],
            'risk_assessment': comprehensive['risk_assessment']
        }
        
        return simplified
    
    def _calculate_wealth_score(self) -> int:
        """
        Calculate overall wealth building score (0-1000)
        """
        base_score = 500
        
        # Income factor
        income_score = min(200, (self.income / 50000) * 50)
        
        # Age factor (younger = better)
        age_score = max(0, (100 - self.age) * 2)
        
        # Current investments
        investment_score = min(150, (self.investments / 100000) * 15)
        
        # Goal alignment
        goal_progress = min(1.0, self.investments / self.goal) if self.goal > 0 else 0
        goal_score = goal_progress * 100
        
        # Risk profile (appropriate = higher score)
        risk_score = {
            'conservative': 60 if self.age > 50 else 40,
            'balanced': 80,
            'growth': 70 if self.age < 50 else 50,
            'aggressive': 60 if self.age < 40 else 30
        }.get(self.risk_profile, 50)
        
        total_score = base_score + income_score + age_score + investment_score + goal_score + risk_score
        
        return min(1000, int(total_score))
    
    def _calculate_recommended_monthly_investment(self) -> int:
        """
        Calculate recommended monthly investment amount
        """
        if self.income <= 0:
            return 5000
        
        expenses = self.profile.get('expenses', self.income * 0.6)
        disposable = self.income - expenses
        
        # 50/30/20 rule - 20% for investments/savings
        recommended = max(5000, int(disposable * 0.2))
        
        # Cap at 50% of disposable income
        recommended = min(recommended, int(disposable * 0.5))
        
        return recommended
    
    def _generate_investment_timeline(self) -> List[Dict]:
        """
        Generate wealth building timeline
        """
        monthly_investment = self._calculate_recommended_monthly_investment()
        current = self.investments
        annual_return = 0.12  # Assuming 12% return
        
        timeline = []
        
        for year in range(0, 31, 5):
            if year == 0:
                amount = current
                milestone = "Current"
            else:
                # Future value calculation
                months = year * 12
                monthly_rate = annual_return / 12
                
                amount = current * ((1 + monthly_rate) ** months)
                amount += monthly_investment * (((1 + monthly_rate) ** months) - 1) / monthly_rate
                amount = int(amount)
                
                milestone = ""
                
                # Add milestones
                if amount >= 1000000 and not any('10L' in t.get('milestone', '') for t in timeline):
                    milestone = "First ₹10 Lakh"
                elif amount >= 10000000 and not any('1Cr' in t.get('milestone', '') for t in timeline):
                    milestone = "₹1 Crore Club"
                elif amount >= 50000000 and not any('5Cr' in t.get('milestone', '') for t in timeline):
                    milestone = "₹5 Crore Milestone"
            
            timeline.append({
                'year': year,
                'age': self.age + year,
                'amount': amount,
                'formatted_amount': self._format_currency(amount),
                'milestone': milestone
            })
            
            if amount >= self.goal * 3:
                break
        
        return timeline
    
    def _format_currency(self, amount: float) -> str:
        """
        Format currency for display
        """
        if amount >= 10000000:
            return f'₹{amount/10000000:.1f}Cr'
        elif amount >= 100000:
            return f'₹{amount/100000:.1f}L'
        elif amount >= 1000:
            return f'₹{amount/1000:.0f}K'
        return f'₹{int(amount)}'


# ==================== UTILITY FUNCTIONS ====================

def create_investment_plan(user_data: Dict) -> Dict:
    """
    Main function to create complete investment plan
    """
    try:
        engine = InvestmentModels(user_data)
        plan = engine.get_portfolio_recommendation()
        
        # Add metadata
        plan['generated_at'] = datetime.now().isoformat()
        plan['plan_id'] = f"WP-{datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
        plan['version'] = "1.0"
        plan['disclaimer'] = "This is AI-generated educational content, not financial advice."
        
        return plan
        
    except Exception as e:
        return {
            'error': str(e),
            'simplified_plan': {
                'wealth_score': 600,
                'portfolio_allocation': {
                    'Large Cap Equity': 40,
                    'Government Bonds': 30,
                    'Gold': 10,
                    'Corporate Bonds': 10,
                    'International Equity': 10
                },
                'monthly_investment': 10000,
                'primary_strategy': 'Balanced Growth',
                'timeline': []
            }
        }


# Example usage
if __name__ == "__main__":
    # Test with sample user
    sample_user = {
        'age': 28,
        'income': 150000,
        'expenses': 60000,
        'investments': 500000,
        'goal': 10000000,
        'risk': 'balanced',
        'experience': 'intermediate'
    }
    
    print("🧠 Wealth Architect AI - Investment Models Engine")
    print("=" * 60)
    
    engine = InvestmentModels(sample_user)
    
    # Test individual models
    print("\n1. Modern Portfolio Theory:")
    mpt = engine.modern_portfolio_theory()
    print(json.dumps(mpt, indent=2))
    
    print("\n2. Goal-Based Investing:")
    goal = engine.goal_based_investing()
    print(json.dumps(goal, indent=2))
    
    print("\n3. Complete Investment Plan:")
    plan = engine.get_optimal_strategy()
    print(json.dumps(plan, indent=2))
    
    print("\n4. Simplified Recommendation:")
    simple = engine.get_portfolio_recommendation()
    print(json.dumps(simple, indent=2))