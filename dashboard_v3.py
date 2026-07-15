import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os

# Define local data storage
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "habits_log.json")

class DailyDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Priya's Daily Reflection Dashboard")
        self.root.geometry("1200x850")
        self.root.configure(bg="#f4f7f6")
        
        self.logs = self.load_data()

        # Styles
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", background="white", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"), foreground="#2c3e50")
        style.configure("Section.TLabel", font=("Segoe UI", 11, "bold"), foreground="#2980b9")
        style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6)
        
        # Main Layout
        main_frame = tk.Frame(root, bg="#f4f7f6", padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        left_container = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        right_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID, padx=15, pady=15, width=450)
        right_frame.pack_propagate(False)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=False, padx=(10, 0))

        # Canvas/Scrollbar setup for Left Container
        canvas = tk.Canvas(left_container, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(left_container, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg="white", padx=20, pady=15)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        
        def configure_interior(event):
            canvas.itemconfigure(1, width=event.width)
        canvas.bind("<Configure>", configure_interior)

        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- GREETING HEADER ---
        greeting_label = tk.Label(self.scrollable_frame, text="✨ Hi Priya, How is your day today? ✨", 
                                  font=("Courier New", 16, "bold"), bg="white", fg="#2c3e50")
        greeting_label.pack(anchor="w", pady=(0, 10))

        # Date Frame
        date_row = tk.Frame(self.scrollable_frame, bg="white")
        date_row.pack(fill=tk.X, pady=(0, 15))
        ttk.Label(date_row, text="Date (YYYY-MM-DD):", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(0, 10))
        self.date_entry = ttk.Entry(date_row, width=15, font=("Segoe UI", 10))
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.pack(side=tk.LEFT)

        # ==========================================
        # SECTION 1: FOOD DIARY
        # ==========================================
        ttk.Label(self.scrollable_frame, text="🍳 1. Food & Diet Tracker", style="Section.TLabel").pack(anchor="w", pady=(10, 5))
        
        self.food_3x_var = tk.StringVar(value="No")
        tk.Checkbutton(self.scrollable_frame, text="Have you had food for all 3 times a day?", variable=self.food_3x_var, 
                       onvalue="Yes", offvalue="No", bg="white", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 10))

        # Breakfast Row
        bf_frame = tk.LabelFrame(self.scrollable_frame, text="🍳 Breakfast", font=("Segoe UI", 9, "bold"), bg="white", padx=10, pady=8)
        bf_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(bf_frame, text="Healthy Meals:").grid(row=0, column=0, sticky="w", padx=5)
        self.bf_healthy = ttk.Entry(bf_frame, font=("Segoe UI", 10))
        self.bf_healthy.grid(row=0, column=1, sticky="ew", padx=5, pady=2)
        ttk.Label(bf_frame, text="Junk Food?").grid(row=0, column=2, sticky="w", padx=5)
        self.bf_junk = ttk.Entry(bf_frame, font=("Segoe UI", 10))
        self.bf_junk.grid(row=0, column=3, sticky="ew", padx=5, pady=2)
        bf_frame.columnconfigure(1, weight=1)
        bf_frame.columnconfigure(3, weight=1)

        # Lunch Row
        lh_frame = tk.LabelFrame(self.scrollable_frame, text="🍛 Lunch", font=("Segoe UI", 9, "bold"), bg="white", padx=10, pady=8)
        lh_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(lh_frame, text="Healthy Meals:").grid(row=0, column=0, sticky="w", padx=5)
        self.lh_healthy = ttk.Entry(lh_frame, font=("Segoe UI", 10))
        self.lh_healthy.grid(row=0, column=1, sticky="ew", padx=5, pady=2)
        ttk.Label(lh_frame, text="Junk Food?").grid(row=0, column=2, sticky="w", padx=5)
        self.lh_junk = ttk.Entry(lh_frame, font=("Segoe UI", 10))
        self.lh_junk.grid(row=0, column=3, sticky="ew", padx=5, pady=2)
        lh_frame.columnconfigure(1, weight=1)
        lh_frame.columnconfigure(3, weight=1)

        # Dinner Row
        dn_frame = tk.LabelFrame(self.scrollable_frame, text="🍽️ Dinner", font=("Segoe UI", 9, "bold"), bg="white", padx=10, pady=8)
        dn_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(dn_frame, text="Healthy Meals:").grid(row=0, column=0, sticky="w", padx=5)
        self.dn_healthy = ttk.Entry(dn_frame, font=("Segoe UI", 10))
        self.dn_healthy.grid(row=0, column=1, sticky="ew", padx=5, pady=2)
        ttk.Label(dn_frame, text="Junk Food?").grid(row=0, column=2, sticky="w", padx=5)
        self.dn_junk = ttk.Entry(dn_frame, font=("Segoe UI", 10))
        self.dn_junk.grid(row=0, column=3, sticky="ew", padx=5, pady=2)
        dn_frame.columnconfigure(1, weight=1)
        dn_frame.columnconfigure(3, weight=1)

        # Tea/Coffee
        tc_frame = tk.Frame(self.scrollable_frame, bg="white")
        tc_frame.pack(fill=tk.X, pady=(0, 15))
        ttk.Label(tc_frame, text="☕ How much Tea/Coffee did you have today?").pack(side=tk.LEFT, padx=(0, 10))
        self.tea_coffee = ttk.Entry(tc_frame, width=25, font=("Segoe UI", 10))
        self.tea_coffee.pack(side=tk.LEFT)

        # ==========================================
        # SECTION 2: SLEEP, STYLE & SELF CARE
        # ==========================================
        ttk.Label(self.scrollable_frame, text="👕 2. Sleep, Grooming & Pampering", style="Section.TLabel").pack(anchor="w", pady=(10, 5))
        
        row1 = tk.Frame(self.scrollable_frame, bg="white")
        row1.pack(fill=tk.X, pady=5)
        self.sleep_good_var = tk.StringVar(value="No")
        tk.Checkbutton(row1, text="Had a good sleep overnight?", variable=self.sleep_good_var, onvalue="Yes", offvalue="No", bg="white").pack(side=tk.LEFT, padx=(0, 20))
        self.groomed_var = tk.StringVar(value="No")
        tk.Checkbutton(row1, text="Groomed & dressed well for the day?", variable=self.groomed_var, onvalue="Yes", offvalue="No", bg="white").pack(side=tk.LEFT)

        ttk.Label(self.scrollable_frame, text="• Dressing style / Outfit description:").pack(anchor="w", pady=(5, 2))
        self.style_entry = ttk.Entry(self.scrollable_frame, font=("Segoe UI", 10))
        self.style_entry.pack(fill=tk.X, pady=(0, 10))

        row2 = tk.Frame(self.scrollable_frame, bg="white")
        row2.pack(fill=tk.X, pady=5)
        self.mirror_conf_var = tk.StringVar(value="No")
        tk.Checkbutton(row2, text="Seeing yourself in the mirror, did you feel confident?", variable=self.mirror_conf_var, onvalue="Yes", offvalue="No (Groom yourself & take a pic!)", bg="white").pack(side=tk.LEFT, padx=(0, 20))
        self.pamper_var = tk.StringVar(value="No")
        tk.Checkbutton(row2, text="Pampered yourself today? (Haircare, Skincare, etc.)", variable=self.pamper_var, onvalue="Yes", offvalue="No", bg="white").pack(side=tk.LEFT)

        # ==========================================
        # SECTION 3: FOR SELF
        # ==========================================
        ttk.Label(self.scrollable_frame, text="🌱 3. For Self", style="Section.TLabel").pack(anchor="w", pady=(15, 5))

        ttk.Label(self.scrollable_frame, text="• Any form of physical activity (atleast 15-20 min):").pack(anchor="w")
        self.physical_act = ttk.Entry(self.scrollable_frame, font=("Segoe UI", 10))
        self.physical_act.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.scrollable_frame, text="• Learn anything new today?").pack(anchor="w")
        self.learned_new = ttk.Entry(self.scrollable_frame, font=("Segoe UI", 10))
        self.learned_new.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.scrollable_frame, text="• Are you upset or angry? (If yes, why?):").pack(anchor="w")
        self.mood_upset = ttk.Entry(self.scrollable_frame, font=("Segoe UI", 10))
        self.mood_upset.pack(fill=tk.X, pady=(0, 10))

        # Row for Screen Time and Cleaning
        row3 = tk.Frame(self.scrollable_frame, bg="white")
        row3.pack(fill=tk.X, pady=5)
        
        c1 = tk.Frame(row3, bg="white")
        c1.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        ttk.Label(c1, text="📱 Screen Time:").pack(anchor="w")
        self.screen_time = ttk.Entry(c1, font=("Segoe UI", 10))
        self.screen_time.pack(fill=tk.X)

        c2 = tk.Frame(row3, bg="white")
        c2.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        self.cleaning_var = tk.StringVar(value="No")
        tk.Checkbutton(c2, text="Cleaning of own space?", variable=self.cleaning_var, onvalue="Yes", offvalue="No", bg="white").pack(anchor="w", pady=(15, 0))

        # NEW: Big Reflection Box replacing the old spendings row
        ttk.Label(self.scrollable_frame, text="📝 Tell me more about the day:").pack(anchor="w", pady=(10, 2))
        self.day_notes = tk.Text(self.scrollable_frame, height=5, font=("Segoe UI", 10), wrap=tk.WORD, bd=1, relief=tk.SOLID)
        self.day_notes.pack(fill=tk.X, pady=(0, 15))

        # Save Button
        save_btn = ttk.Button(self.scrollable_frame, text="💾 Save Entry", command=self.save_entry)
        save_btn.pack(fill=tk.X, pady=(10, 10))

        # --- RIGHT SIDE: HISTORY DISPLAY ---
        history_header = ttk.Label(right_frame, text="📜 History Logs", style="Header.TLabel", background="white")
        history_header.pack(anchor="w", pady=(0, 15))

        self.history_display = tk.Text(right_frame, font=("Segoe UI", 10), wrap=tk.WORD, state=tk.DISABLED, bg="#f9f9f9")
        self.history_display.pack(fill=tk.BOTH, expand=True)
        
        self.update_history_display()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def save_entry(self):
        date = self.date_entry.get().strip()
        if not date:
            messagebox.showerror("Error", "Please provide a valid date.")
            return

        self.logs[date] = {
            "date": date,
            "food_3x": self.food_3x_var.get(),
            "bf_healthy": self.bf_healthy.get().strip(),
            "bf_junk": self.bf_junk.get().strip(),
            "lh_healthy": self.lh_healthy.get().strip(),
            "lh_junk": self.lh_junk.get().strip(),
            "dn_healthy": self.dn_healthy.get().strip(),
            "dn_junk": self.dn_junk.get().strip(),
            "tea_coffee": self.tea_coffee.get().strip(),
            "sleep_good": self.sleep_good_var.get(),
            "groomed": self.groomed_var.get(),
            "style": self.style_entry.get().strip(),
            "mirror_confident": self.mirror_conf_var.get(),
            "pampered_self": self.pamper_var.get(),
            "physical_activity": self.physical_act.get().strip(),
            "learned_new": self.learned_new.get().strip(),
            "mood_upset": self.mood_upset.get().strip(),
            "screen_time": self.screen_time.get().strip(),
            "cleaned_space": self.cleaning_var.get(),
            "day_notes": self.day_notes.get("1.0", tk.END).strip() # Saving the new open-ended box
        }

        try:
            with open(DATA_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.logs, f, indent=4)
            
            # Clear Entries
            self.bf_healthy.delete(0, tk.END)
            self.bf_junk.delete(0, tk.END)
            self.lh_healthy.delete(0, tk.END)
            self.lh_junk.delete(0, tk.END)
            self.dn_healthy.delete(0, tk.END)
            self.dn_junk.delete(0, tk.END)
            self.tea_coffee.delete(0, tk.END)
            self.style_entry.delete(0, tk.END)
            self.physical_act.delete(0, tk.END)
            self.learned_new.delete(0, tk.END)
            self.mood_upset.delete(0, tk.END)
            self.screen_time.delete(0, tk.END)
            self.day_notes.delete("1.0", tk.END) # Clear text area
            
            # Reset Checkboxes
            self.food_3x_var.set("No")
            self.sleep_good_var.set("No")
            self.groomed_var.set("No")
            self.mirror_conf_var.set("No")
            self.pamper_var.set("No")
            self.cleaning_var.set("No")

            self.update_history_display()
            messagebox.showinfo("Saved!", "Entry successfully written to local disk.")
        except Exception as e:
            messagebox.showerror("Write Error", f"Unable to save: {e}")

    def update_history_display(self):
        self.history_display.config(state=tk.NORMAL)
        self.history_display.delete("1.0", tk.END)

        if not self.logs:
            self.history_display.insert(tk.END, "No entries saved yet.")
            self.history_display.config(state=tk.DISABLED)
            return

        for date in sorted(self.logs.keys(), reverse=True):
            e = self.logs[date]
            self.history_display.insert(tk.END, f"📅 DATE: {date}\n", "date_tag")
            
            self.history_display.insert(tk.END, "  🍕 Food Breakdown:\n", "sub_tag")
            self.history_display.insert(tk.END, f"     • Had 3 meals: {e.get('food_3x','No')} | Tea/Coffee: {e.get('tea_coffee','-')}\n")
            self.history_display.insert(tk.END, f"     • Breakfast: [Healthy: {e.get('bf_healthy','-')}] | [Junk: {e.get('bf_junk','-')}]\n")
            self.history_display.insert(tk.END, f"     • Lunch: [Healthy: {e.get('lh_healthy','-')}] | [Junk: {e.get('lh_junk','-')}]\n")
            self.history_display.insert(tk.END, f"     • Dinner: [Healthy: {e.get('dn_healthy','-')}] | [Junk: {e.get('dn_junk','-')}]\n")
            
            self.history_display.insert(tk.END, "  👕 Sleep & Grooming:\n", "sub_tag")
            self.history_display.insert(tk.END, f"     • Good Sleep: {e.get('sleep_good','-')} | Groomed: {e.get('groomed','-')} | Style: {e.get('style','-')}\n")
            self.history_display.insert(tk.END, f"     • Confident in Mirror: {e.get('mirror_confident','-')} | Pampered: {e.get('pampered_self','-')}\n")
            
            self.history_display.insert(tk.END, "  🌱 For Self:\n", "sub_tag")
            self.history_display.insert(tk.END, f"     • Activity: {e.get('physical_activity','-')} | Learning: {e.get('learned_new','-')}\n")
            self.history_display.insert(tk.END, f"     • Mood Upset? {e.get('mood_upset','No')} | Screen: {e.get('screen_time','-')} | Cleaned: {e.get('cleaned_space','-')}\n")
            
            if e.get('day_notes'):
                self.history_display.insert(tk.END, "  📝 Day Review:\n", "sub_tag")
                self.history_display.insert(tk.END, f"     \"{e['day_notes']}\"\n")
            
            self.history_display.insert(tk.END, "\n" + "═"*50 + "\n\n")

        self.history_display.tag_config("date_tag", font=("Segoe UI", 11, "bold"), foreground="#2980b9")
        self.history_display.tag_config("sub_tag", font=("Segoe UI", 9, "bold"), foreground="#7f8c8d")
        self.history_display.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = DailyDashboard(root)
    root.mainloop()