import tkinter as tk
from tkinter import ttk
from rules import rules
from inference import forward_chaining


class ExpertSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Laptop Troubleshooting Expert System")
        self.root.geometry("850x750")
        self.root.configure(bg="#eef3f9")

        # ---------------- HEADER ----------------
        header = tk.Label(
            root,
            text="Laptop Troubleshooting Expert System",
            font=("Segoe UI", 20, "bold"),
            bg="#1f4e79",
            fg="white",
            pady=15
        )
        header.pack(fill="x")

        subheader = tk.Label(
            root,
            text="Select all symptoms you are experiencing:",
            font=("Segoe UI", 12),
            bg="#eef3f9",
            pady=10
        )
        subheader.pack()

        # ---------------- SCROLLABLE FRAME ----------------
        container = tk.Frame(root, bg="#eef3f9")
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(container, bg="#eef3f9", highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#eef3f9")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.vars = {}

        # ---------------- ALL SUBSYSTEMS ----------------
        self.create_section(scrollable_frame, "Power & Startup", [
            ("power_on", "Laptop powers on"),
            ("charging_light", "Charging light is on"),
            ("screen_black", "Screen is black"),
            ("restarts_on_startup", "Restarts during startup"),
            ("battery_removed_works", "Works when battery removed"),
        ])

        self.create_section(scrollable_frame, "Performance", [
            ("slow_performance", "Performance is slow"),
            ("many_apps_running", "Many applications running"),
            ("disk_full", "Disk usage above 90%"),
            ("freezing", "System freezes frequently"),
            ("long_uptime", "Running for long time"),
            ("improves_after_restart", "Improves after restart"),
        ])

        self.create_section(scrollable_frame, "Overheating", [
            ("overheating", "Laptop overheating"),
            ("fan_loud", "Fan is loud"),
            ("sudden_shutdown", "Sudden shutdown occurs"),
            ("used_on_bed", "Used on soft surface"),
        ])

        self.create_section(scrollable_frame, "Network", [
            ("wifi_not_visible", "Wi-Fi not visible"),
            ("other_devices_work", "Other devices can connect"),
            ("wifi_connected", "Wi-Fi connected"),
            ("internet_slow", "Internet is slow"),
            ("wifi_disconnects", "Wi-Fi disconnects"),
            ("weak_signal", "Weak signal"),
            ("wifi_not_connecting", "Cannot connect to Wi-Fi"),
            ("airplane_mode", "Airplane mode enabled"),
        ])

        self.create_section(scrollable_frame, "Battery", [
            ("battery_drains_fast", "Battery drains fast"),
            ("brightness_high", "Brightness high"),
            ("battery_not_charging", "Battery not charging"),
            ("battery_percentage_jumps", "Battery % jumps suddenly"),
        ])

        self.create_section(scrollable_frame, "Peripherals", [
            ("no_sound", "No sound"),
            ("not_muted", "System not muted"),
            ("keyboard_not_working", "Keyboard not working"),
            ("external_keyboard_works", "External keyboard works"),
            ("touchpad_not_working", "Touchpad not working"),
            ("external_mouse_works", "External mouse works"),
            ("usb_not_detected", "USB not detected"),
            ("usb_works_elsewhere", "USB works elsewhere"),
            ("webcam_not_working", "Webcam not working"),
            ("camera_permission_disabled", "Camera permission disabled"),
            ("mic_not_working", "Microphone not working"),
            ("mic_not_muted", "Microphone not muted"),
        ])

        # ---------------- BUTTON FRAME ----------------
        button_frame = tk.Frame(root, bg="#eef3f9")
        button_frame.pack(pady=15)

        diagnose_btn = tk.Button(
            button_frame,
            text="Run Diagnosis",
            font=("Segoe UI", 12, "bold"),
            bg="#2e75b6",
            fg="white",
            width=18,
            command=self.run_diagnosis
        )
        diagnose_btn.grid(row=0, column=0, padx=10)

        reset_btn = tk.Button(
            button_frame,
            text="Reset",
            font=("Segoe UI", 12),
            bg="#c00000",
            fg="white",
            width=18,
            command=self.reset_form
        )
        reset_btn.grid(row=0, column=1, padx=10)

        # ---------------- RESULT BOX ----------------
        self.result_box = tk.Text(
            root,
            height=8,
            font=("Segoe UI", 11),
            bg="white",
            wrap="word"
        )
        self.result_box.pack(fill="x", padx=20, pady=10)

    def create_section(self, parent, title, questions):
        frame = tk.LabelFrame(
            parent,
            text=title,
            font=("Segoe UI", 12, "bold"),
            bg="#dce6f1",
            padx=10,
            pady=10
        )
        frame.pack(fill="x", padx=25, pady=10)

        for key, text in questions:
            var = tk.BooleanVar()
            self.vars[key] = var
            tk.Checkbutton(
                frame,
                text=text,
                variable=var,
                bg="#dce6f1",
                anchor="w"
            ).pack(fill="x")

    def run_diagnosis(self):
        facts = {key: var.get() for key, var in self.vars.items()}
        results = forward_chaining(facts, rules)

        self.result_box.delete("1.0", tk.END)
        self.result_box.insert(tk.END, "Diagnosis Results:\n\n")

        for r in results:
            self.result_box.insert(tk.END, "- " + r + "\n")

    def reset_form(self):
        for var in self.vars.values():
            var.set(False)
        self.result_box.delete("1.0", tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpertSystemGUI(root)
    root.mainloop()