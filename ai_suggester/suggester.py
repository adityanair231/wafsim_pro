from transformers import pipeline

def suggest_rules(traffic_summary):
    summarizer = pipeline("text-generation", model="gpt2")
    return summarizer(f"Suggest WAF rules for: {traffic_summary}", max_length=100)