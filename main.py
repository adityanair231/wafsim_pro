import time
import os
import yaml
from traffic_replay.replayer import replay_pcap
from rule_engine.engine import Rule
from simulation_env.sandbox import test_packet
from forensic_logger.logger import ForensicLogger
from plugin_loader.loader import load_plugin
from visualizer.timeline import plot_hits
from ai_suggester.suggester import suggest_rules

# Load config
with open("config.yaml") as f:
    config = yaml.safe_load(f)

# Initialize logger
logger = ForensicLogger(key=os.urandom(32))
hits = []

# Load static rules from config
rules = [Rule(r["id"], r["pattern"]) for r in config["rules"]["static"]]

# Load plugin rules
plugin_dir = config.get("plugin_directory", "plugins/")
for file in os.listdir(plugin_dir):
    if file.endswith(".py"):
        plugin = load_plugin(os.path.join(plugin_dir, file))
        rules.extend(plugin.get_rules())

# Simulate traffic
demo_packets = ["GET /admin", "POST /login", "GET /index", "GET /search?q=SELECT * FROM users"]
for pkt in demo_packets:
    print(f"Testing packet: {pkt}")
    matched = test_packet(pkt, rules)
    if matched:
        print(f"Matched rules: {matched}")
        logger.log(f"{time.time()} - {pkt} - {matched}")
        hits.append(time.time())
    time.sleep(config.get("replay_speed", 1.0))

# AI rule suggestions
summary = "Suspicious traffic with SQL keywords and admin access"
suggested = suggest_rules(summary)
print("AI Suggested Rules:", suggested[0]['generated_text'])

# Visualize hits
plot_hits(hits)