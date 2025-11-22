class Rule:
    def __init__(self, id, pattern):
        self.id = id
        self.pattern = pattern

    def match(self, packet):
        return self.pattern in str(packet)