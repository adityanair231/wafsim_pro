import sys
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import yaml
import os
import time
from rule_engine.engine import Rule
from plugin_loader.loader import load_plugin
from ai_suggester.suggester import suggest_rules
from visualizer.timeline import plot_hits
from forensic_logger.logger import ForensicLogger

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load config
with open("config.yaml") as f:
    config = yaml.safe_load(f)

# Logger
logger = ForensicLogger(key=os.urandom(32))
hits = []

# GUI setup
app = tk.Tk()
app.title("WAFSim Pro 🔐🧠")
app.geometry("700x600")

output = scrolledtext.ScrolledText(app, wrap=tk.WORD, width=80, height=20)
output.pack(pady=10)

def log(msg):
    output.insert(tk.END, f"{msg}\n")
    output.see(tk.END)

def test_packet(packet, rules):
    results = []
    for rule in rules:
        if rule.match(packet):
            results.append(rule.id)
    return results

# Load static rules
rules = [Rule(r["id"], r["pattern"]) for r in config["rules"]["static"]]

def replay_traffic():
    demo_packets = ["GET /admin", "POST /login", "GET /index", "GET /search?q=SELECT * FROM users"]
    for pkt in demo_packets:
        log(f"Replaying: {pkt}")
        matched = test_packet(pkt, rules)
        if matched:
            log(f"Matched rules: {matched}")
            logger.log(f"{time.time()} - {pkt} - {matched}")
            hits.append(time.time())
        time.sleep(config.get("replay_speed", 1.0))

def suggest_rules_gui():
    summary = "Suspicious traffic with SQL keywords"
    suggestions = suggest_rules(summary)
    log("AI Suggested Rules:")
    log(suggestions[0]['generated_text'])

def load_plugin_gui():
    path = filedialog.askopenfilename()
    plugin = load_plugin(path)
    plugin_rules = plugin.get_rules()
    rules.extend(plugin_rules)
    log(f"Loaded {len(plugin_rules)} plugin rules from {os.path.basename(path)}")

def visualize_hits():
    if hits:
        plot_hits(hits)
    else:
        messagebox.showinfo("No Hits", "No rule hits to visualize yet.")

def view_config():
    with open("config.yaml") as f:
        cfg = f.read()
    log("Current config.yaml:")
    log(cfg)

# Buttons
tk.Button(app, text="Replay Traffic", command=replay_traffic).pack(pady=5)
tk.Button(app, text="Suggest Rules (AI)", command=suggest_rules_gui).pack(pady=5)
tk.Button(app, text="Load Plugin", command=load_plugin_gui).pack(pady=5)
tk.Button(app, text="Visualize Hits", command=visualize_hits).pack(pady=5)
tk.Button(app, text="View Config", command=view_config).pack(pady=5)

if __name__ == "__main__":
    app.mainloop()