from rule_engine.engine import Rule

def get_rules():
    return [
        Rule("P1", "DROP TABLE"),
        Rule("P2", "' OR 1=1"),
    ]