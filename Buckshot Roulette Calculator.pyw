import tkinter as tk
from tkinter import ttk
import ctypes

# Enable DPI awareness for Windows - use system DPI aware mode
try:
    ctypes.windll.user32.SetProcessDPIAware()
except:
    pass

class BuckshotRouletteCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Buckshot Roulette Calculator")
        self.root.resizable(False, False)
        
        # Configure colors
        self.blank_color = "#4A90E2"  # Blue
        self.live_color = "#E74C3C"   # Red
        self.grey_color = "#95A5A6"
        self.bg_color = "#2C3E50"
        self.fg_color = "#ECF0F1"
        
        self.root.configure(bg=self.bg_color)
        
        # Data storage
        self.bullets = [None] * 8  # None, 'B', or 'L'
        self.total_blanks = tk.IntVar(value=0)
        self.total_lives = tk.IntVar(value=0)
        
        self.setup_ui()
        
        # Trace variables to update stats AFTER UI is created
        self.total_blanks.trace('w', self.update_stats)
        self.total_lives.trace('w', self.update_stats)
        
    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=20)
        main_frame.pack()
        
        # Bullets display frame
        bullets_frame = tk.Frame(main_frame, bg=self.bg_color)
        bullets_frame.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        self.bullet_labels = []
        self.phone_labels = []
        self.blank_buttons = []
        self.live_buttons = []
        
        for i in range(8):
            # Container for each bullet
            bullet_container = tk.Frame(bullets_frame, bg=self.bg_color)
            bullet_container.grid(row=0, column=i, padx=5)
            
            # Phone info display (smaller box above)
            phone_label = tk.Label(
                bullet_container,
                text="",
                width=4,
                height=1,
                bg=self.bg_color,
                fg="white",
                font=("Arial", 8),
                relief="flat"
            )
            phone_label.pack(pady=(0, 2))
            self.phone_labels.append(phone_label)
            
            # Bullet display box with number
            bullet_label = tk.Label(
                bullet_container,
                text=str(i + 1),
                width=4,
                height=2,
                bg=self.grey_color,
                fg="white",
                font=("Arial", 14, "bold"),
                relief="raised",
                bd=2
            )
            bullet_label.pack(pady=(0, 5))
            self.bullet_labels.append(bullet_label)
            
            # Buttons frame
            buttons_frame = tk.Frame(bullet_container, bg=self.bg_color)
            buttons_frame.pack()
            
            # Blank button
            blank_btn = tk.Button(
                buttons_frame,
                text="B",
                width=2,
                bg=self.blank_color,
                fg="white",
                font=("Arial", 10, "bold"),
                command=lambda idx=i: self.set_bullet(idx, 'B')
            )
            blank_btn.pack(side=tk.LEFT, padx=2)
            self.blank_buttons.append(blank_btn)
            
            # Live button
            live_btn = tk.Button(
                buttons_frame,
                text="L",
                width=2,
                bg=self.live_color,
                fg="white",
                font=("Arial", 10, "bold"),
                command=lambda idx=i: self.set_bullet(idx, 'L')
            )
            live_btn.pack(side=tk.LEFT, padx=2)
            self.live_buttons.append(live_btn)
        
        # Bottom section frame
        bottom_frame = tk.Frame(main_frame, bg=self.bg_color)
        bottom_frame.grid(row=1, column=0, columnspan=2, pady=(0, 15))
        
        # Phone calculator (left side)
        phone_frame = tk.LabelFrame(
            bottom_frame,
            text="Phone",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        phone_frame.grid(row=0, column=0, padx=(0, 20), sticky="n")
        
        tk.Label(
            phone_frame,
            text="Position:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9)
        ).grid(row=0, column=0, pady=2)
        
        self.phone_position = tk.Spinbox(
            phone_frame,
            from_=1,
            to=8,
            width=5,
            font=("Arial", 10)
        )
        self.phone_position.grid(row=0, column=1, padx=5, pady=2)
        
        phone_blank_btn = tk.Button(
            phone_frame,
            text="Blank",
            bg=self.blank_color,
            fg="white",
            font=("Arial", 9, "bold"),
            command=lambda: self.phone_calculate('B')
        )
        phone_blank_btn.grid(row=1, column=0, pady=5, padx=2)
        
        phone_live_btn = tk.Button(
            phone_frame,
            text="Live",
            bg=self.live_color,
            fg="white",
            font=("Arial", 9, "bold"),
            command=lambda: self.phone_calculate('L')
        )
        phone_live_btn.grid(row=1, column=1, pady=5, padx=2)
        
        # Right side container
        right_container = tk.Frame(bottom_frame, bg=self.bg_color)
        right_container.grid(row=0, column=1, sticky="n")
        
        # Round setup
        setup_frame = tk.LabelFrame(
            right_container,
            text="Round Setup",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        setup_frame.pack(pady=(0, 10))
        
        tk.Label(
            setup_frame,
            text="Blanks:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9)
        ).grid(row=0, column=0, pady=2, sticky="e")
        
        blanks_spinbox = tk.Spinbox(
            setup_frame,
            from_=0,
            to=8,
            textvariable=self.total_blanks,
            width=5,
            font=("Arial", 10)
        )
        blanks_spinbox.grid(row=0, column=1, padx=5, pady=2)
        
        tk.Label(
            setup_frame,
            text="Lives:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9)
        ).grid(row=1, column=0, pady=2, sticky="e")
        
        lives_spinbox = tk.Spinbox(
            setup_frame,
            from_=0,
            to=8,
            textvariable=self.total_lives,
            width=5,
            font=("Arial", 10)
        )
        lives_spinbox.grid(row=1, column=1, padx=5, pady=2)
        
        # Stats frame
        stats_frame = tk.LabelFrame(
            right_container,
            text="Statistics",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        stats_frame.pack()
        
        tk.Label(
            stats_frame,
            text="Bullets Left:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9)
        ).grid(row=0, column=0, pady=2, sticky="w")
        
        self.bullets_left_label = tk.Label(
            stats_frame,
            text="0",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9, "bold")
        )
        self.bullets_left_label.grid(row=0, column=1, pady=2, sticky="e", padx=(10, 0))
        
        tk.Label(
            stats_frame,
            text="Chance For Blank:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9)
        ).grid(row=1, column=0, pady=2, sticky="w")
        
        self.blank_chance_label = tk.Label(
            stats_frame,
            text="0%",
            bg=self.bg_color,
            fg=self.blank_color,
            font=("Arial", 9, "bold")
        )
        self.blank_chance_label.grid(row=1, column=1, pady=2, sticky="e", padx=(10, 0))
        
        tk.Label(
            stats_frame,
            text="Chance For Live:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 9)
        ).grid(row=2, column=0, pady=2, sticky="w")
        
        self.live_chance_label = tk.Label(
            stats_frame,
            text="0%",
            bg=self.bg_color,
            fg=self.live_color,
            font=("Arial", 9, "bold")
        )
        self.live_chance_label.grid(row=2, column=1, pady=2, sticky="e", padx=(10, 0))
        
        # Reset button (centered at bottom)
        reset_btn = tk.Button(
            main_frame,
            text="RESET",
            bg="#E67E22",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15,
            height=2,
            command=self.reset
        )
        reset_btn.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        
    def set_bullet(self, index, bullet_type):
        """Set a bullet at the given index"""
        self.bullets[index] = bullet_type
        self.update_bullet_display(index)
        self.update_stats()
        
    def update_bullet_display(self, index):
        """Update the visual display of a bullet"""
        label = self.bullet_labels[index]
        if self.bullets[index] == 'B':
            label.config(
                text=f"{index + 1}\nB",
                bg=self.blank_color
            )
        elif self.bullets[index] == 'L':
            label.config(
                text=f"{index + 1}\nL",
                bg=self.live_color
            )
        else:
            label.config(
                text=str(index + 1),
                bg=self.grey_color
            )
            
    def phone_calculate(self, bullet_type):
        """Calculate the actual bullet position based on phone info and show it above"""
        try:
            phone_pos = int(self.phone_position.get())
            if phone_pos < 1 or phone_pos > 8:
                return
                
            # Count how many bullets have been shot (set)
            shots_fired = sum(1 for b in self.bullets if b is not None)
            
            # Actual position is: shots_fired + phone_position
            actual_index = shots_fired + phone_pos - 1
            
            if actual_index < 8:
                # Update the phone label above the bullet
                phone_label = self.phone_labels[actual_index]
                if bullet_type == 'B':
                    phone_label.config(text="B", fg=self.blank_color, font=("Arial", 8, "bold"))
                else:
                    phone_label.config(text="L", fg=self.live_color, font=("Arial", 8, "bold"))
                
        except ValueError:
            pass
    
    def update_stats(self, *args):
        """Update the statistics display"""
        # Count what's been shot
        blanks_shot = sum(1 for b in self.bullets if b == 'B')
        lives_shot = sum(1 for b in self.bullets if b == 'L')
        
        # Calculate remaining - handle empty spinbox values
        try:
            total_blanks = self.total_blanks.get()
        except:
            total_blanks = 0
            
        try:
            total_lives = self.total_lives.get()
        except:
            total_lives = 0
        
        blanks_remaining = total_blanks - blanks_shot
        lives_remaining = total_lives - lives_shot
        bullets_left = blanks_remaining + lives_remaining
        
        # Update labels
        self.bullets_left_label.config(text=str(bullets_left))
        
        # Calculate percentages
        if bullets_left > 0:
            blank_percentage = (blanks_remaining / bullets_left) * 100
            live_percentage = (lives_remaining / bullets_left) * 100
            self.blank_chance_label.config(text=f"{blanks_remaining} ({blank_percentage:.1f}%)")
            self.live_chance_label.config(text=f"{lives_remaining} ({live_percentage:.1f}%)")
        else:
            self.blank_chance_label.config(text="0 (0%)")
            self.live_chance_label.config(text="0 (0%)")
            
    def reset(self):
        """Reset all bullets and counters"""
        self.bullets = [None] * 8
        for i in range(8):
            self.update_bullet_display(i)
            self.phone_labels[i].config(text="", fg="white")
        self.total_blanks.set(0)
        self.total_lives.set(0)
        self.phone_position.delete(0, tk.END)
        self.phone_position.insert(0, "1")
        self.update_stats()

def main():
    root = tk.Tk()
    app = BuckshotRouletteCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()