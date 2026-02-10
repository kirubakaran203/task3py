def normalize_feature_importance(feature_dict):
    total = sum(feature_dict.values())

    normalized = {}
    for feature, importance in feature_dict.items():
        normalized[feature] = importance / total

    return normalized
features = {
    "age": 20,
    "salary": 30,
    "experience": 50
}

result = normalize_feature_importance(features)
print(result)
