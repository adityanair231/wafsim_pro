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
def get_resource_path(filename):
    if getattr(sys, 'frozen', False):  # Running as .exe
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, filename)

config_path = get_resource_path("config.yaml")
with open(config_path, "r") as f:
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

def replay_traffic(self):
    self.output.insert(tk.END, "Replaying traffic...\n")
    packets = ["GET /index.html", "DROP TABLE users", "POST /login"]

    for i, packet in enumerate(packets, 1):
        matched = False
        for rule in getattr(self, "rules", []):
            if rule.match(packet):
                self.output.insert(tk.END, f"[+] Packet {i} matched rule {rule.id}\n")
                matched = True
                break
        if not matched:
            self.output.insert(tk.END, f"[-] Packet {i} passed\n")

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

def visualize_hits(self):
    import matplotlib.pyplot as plt

    # Dummy data for demo
    labels = ['Matched', 'Passed']
    values = [5, 12]

    plt.figure(figsize=(6, 4))
    plt.bar(labels, values, color='green')
    plt.title("Traffic Evaluation Summary")
    plt.xlabel("Result")
    plt.ylabel("Packet Count")
    plt.tight_layout()
    plt.show()

def view_config(self):
    try:
        config_path = get_resource_path("config.yaml")
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)
        self.output.insert(tk.END, "Loaded config:\n")
        for key, value in config.items():
            self.output.insert(tk.END, f"{key}: {value}\n")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load config.yaml\n{e}")

def apply_rules(self):
    raw_text = self.rule_editor.get("1.0", tk.END).strip()
    self.output.insert(tk.END, "[*] Updating rules...\n")

    self.rules = []
    for line in raw_text.splitlines():
        if line:
            try:
                rule_id, pattern = line.split(":", 1)
                self.rules.append(Rule(rule_id.strip(), pattern.strip()))
                self.output.insert(tk.END, f"[+] Rule {rule_id.strip()} loaded\n")
            except ValueError:
                self.output.insert(tk.END, f"[!] Invalid rule format: {line}\n")

# Buttons
class WAFSimGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("WAFSim Pro — Terminal Mode")

        # Hacker theme
        self.bg_color = "#000000"
        self.fg_color = "#00FF00"
        self.font = ("Courier New", 10, "bold")
        self.root.configure(bg=self.bg_color)

        # GUI widgets (banner, buttons, output box, rule editor, etc.)
        ...

tk.Button(app, text="Replay Traffic", command=replay_traffic).pack(pady=5)
tk.Button(app, text="Suggest Rules (AI)", command=suggest_rules_gui).pack(pady=5)
tk.Button(app, text="Load Plugin", command=load_plugin_gui).pack(pady=5)
#tk.Button(app, text="Visualize Hits", command=visualize_hits).pack(pady=5)
#tk.Button(app, text="View Config", command=view_config).pack(pady=5)


if __name__ == "__main__":
    app.mainloop()