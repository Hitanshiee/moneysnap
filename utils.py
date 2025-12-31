"""
AI Analysis Module for MoneySnap
Uses rule-based AI simulation (replace with actual LLM API in production)
"""

def generate_ai_analysis(metrics):
    """
    Generate human-like money story from metrics
    This simulates AI - replace with actual LLM call in production
    """
    
    # Extract data
    raw_data = metrics.get('rawData', {})
    income = raw_data.get('income', 0)
    fixed = raw_data.get('fixed', 0)
    spending = raw_data.get('spending', 0)
    workdays = raw_data.get('workdays', 22)
    savings = raw_data.get('savings', 0)
    
    daily_earn = metrics.get('dailyEarn', 0)
    workdays_for_fixed = metrics.get('workdaysForFixed', 0)
    leak_percentage = float(metrics.get('leakPercentage', 0))
    busy_score = metrics.get('busyScore', 0)
    risk_level = metrics.get('riskLevel', 'Medium')
    risk_color = metrics.get('riskColor', '🟠')
    
    # Generate AI story based on patterns
    story_parts = []
    
    # Opening statement
    if income > 0:
        story_parts.append(f"You earn ₹{income:,} per month.")
    
    # Fixed costs analysis
    if fixed > 0:
        fixed_percent = (fixed / income * 100) if income > 0 else 0
        if fixed_percent > 50:
            story_parts.append(f"A significant portion (₹{fixed:,}) is already committed to fixed costs before the month begins.")
        else:
            story_parts.append(f"₹{fixed:,} goes to fixed costs each month.")
    
    # Spending analysis
    if spending > 0:
        story_parts.append(f"You spend approximately ₹{spending:,} monthly on other expenses.")
    
    # Work-money relationship
    if daily_earn > 0:
        story_parts.append(f"This means you earn ₹{daily_earn:,} for each day you work.")
    
    # Key insight
    if workdays_for_fixed > 0:
        story_parts.append(f"The first {workdays_for_fixed} workdays of your month only cover your fixed costs.")
    
    # Leak detection
    if leak_percentage > 30:
        story_parts.append(f"About {leak_percentage}% of your income may be leaking through small, unplanned expenses.")
    
    # Emotional understanding
    if busy_score > 60:
        story_parts.append("You work hard, but the money doesn't seem to grow with your effort. This is a common pattern.")
    elif savings == 0:
        story_parts.append("You're living month-to-month, which creates financial stress.")
    
    # Combine story
    ai_story = " ".join(story_parts)
    
    # Generate score explanation
    if risk_level == 'High':
        score_exp = "You're working hard but money disappears quickly. Focus on reducing one major expense."
    elif risk_level == 'Medium':
        score_exp = "Your money needs better allocation. Small changes can create breathing room."
    else:
        score_exp = "You have good foundation. Optimizing further could accelerate your goals."
    
    # Month-end shock analysis
    days_until_tight = metrics.get('daysUntilTight', 15)
    if days_until_tight < 10:
        month_end = "Money feels tight very early in the month, often before day 15."
    elif days_until_tight < 20:
        month_end = f"Financial pressure typically builds around day {days_until_tight}, when spending catches up."
    else:
        month_end = "You have good runway through the month, but could optimize further."
    
    # Work-money aha moment
    if daily_earn > 0:
        work_aha = f"Every workday earns you ₹{daily_earn:,}. The first {workdays_for_fixed} days pay for necessities. Real discretionary earning starts after that."
    
    # Generate ONE piece of advice
    advice_options = [
        f"Next month, pause all non-essential spending after day {days_until_tight - 5}.",
        f"Try saving just ₹{max(100, daily_earn // 10)} from one workday's earnings each week.",
        f"Review your last 3 months of bank statements and identify your top 3 spending categories.",
        f"For one week, track every ₹100 you spend. Just observe without judging.",
        f"Consider if you could reduce one fixed cost by 10% in the next 6 months."
    ]
    
    # Select advice based on metrics
    if leak_percentage > 25:
        ai_advice = "Track all small expenses for 3 days to find where money leaks."
    elif savings == 0:
        ai_advice = "Set up automatic transfer of ₹500 to a separate account on payday."
    else:
        ai_advice = advice_options[hash(str(metrics)) % len(advice_options)]
    
    # Construct final response
    return {
        'story': ai_story,
        'score': f"{risk_color} {risk_level} Risk",
        'scoreExplanation': score_exp,
        'monthEndShock': month_end,
        'workMoneyAha': work_aha,
        'advice': ai_advice,
        'version': 'ai-v1.0'
    }

# Example actual LLM integration (commented out - for production)
# """
# import openai

# def generate_ai_analysis_llm(metrics):
#     # Uncomment and configure with your API key for real AI
    
#     prompt = f"""
#     Analyze this financial situation:
#     Income: ₹{metrics['rawData']['income']}/month
#     Fixed costs: ₹{metrics['rawData']['fixed']}
#     Spending: ₹{metrics['rawData']['spending']}
#     Work days: {metrics['rawData']['workdays']}/month
#     Savings: ₹{metrics['rawData']['savings']}
    
#     Key metrics:
#     - Earns ₹{metrics['dailyEarn']}/workday
#     - First {metrics['workdaysForFixed']} days cover fixed costs
#     - {metrics['leakPercentage']}% potential leakage
#     - Busy score: {metrics['busyScore']} ({metrics['riskLevel']} risk)
    
#     Explain this in simple, kind language as a money story.
#     Then give ONE practical next step.
#     """
    
#     response = openai.ChatCompletion.create(
#         model="gpt-4",
#         messages=[
#             {"role": "system", "content": "You are a kind financial coach. Explain money situations simply without judgment."},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.7,
#         max_tokens=500
#     )
    
#     return parse_llm_response(response.choices[0].message.content)
# """