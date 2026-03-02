def forward_chaining(facts, rules):
    conclusions = []

    for rule in rules:
        if all(facts.get(k) == v for k, v in rule["conditions"].items()):
            conclusions.append(rule["conclusion"])

    return conclusions if conclusions else ["No diagnosis found."]