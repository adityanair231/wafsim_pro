def test_packet(packet, rules):
    results = []
    for rule in rules:
        if rule.match(packet):
            results.append(rule.id)
    return results