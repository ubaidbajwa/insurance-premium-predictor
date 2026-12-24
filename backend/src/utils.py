def create_features(data) -> dict:
    # 1. Age Group
    if data.age < 25:
        age_group = 'young'
    elif data.age < 45:
        age_group = 'adult'
    elif data.age < 60:
        age_group = 'middle_aged'
    else:
        age_group = 'senior'

    # 2. Lifestyle Risk (BMI + Smoker)
    if data.smoker == 'yes' and data.bmi > 30:
        lifestyle_risk = 'high'
    elif data.smoker == 'yes' and 27 < data.bmi <= 30:
        lifestyle_risk = 'medium'
    else:
        lifestyle_risk = 'low'

    # Return the exact dictionary that matches our model's training columns
    return {
        'bmi': [data.bmi],
        'children': [data.children],
        'age_group': [age_group],
        'lifestyle_risk': [lifestyle_risk]
    }