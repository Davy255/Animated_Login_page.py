import tkinter as tk
import random
import math

class AnimatedLoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Professional System Login")
        self.width = 900
        self.height = 600
        
        # Center the window on screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x_cordinate = int((screen_width/2) - (self.width/2))
        y_cordinate = int((screen_height/2) - (self.height/2))
        self.root.geometry(f"{self.width}x{self.height}+{x_cordinate}+{y_cordinate}")
        
        self.root.configure(bg="#0F172A") # Deep Slate/Navy
        self.root.resizable(False, False)

        # Canvas for the background animations
        self.canvas = tk.Canvas(root, width=self.width, height=self.height,
                                bg="#0F172A", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Generate the swarm
        self.bees = []
        for _ in range(15): # Adjust number to increase/decrease bees
            self.create_bee()

        # Overlay the login box
        self.create_login_frame()
        
        # Start the animation loop
        self.animate()

    def create_bee(self):
        # Random starting positions
        x = random.randint(50, self.width - 50)
        y = random.randint(50, self.height - 50)

        # 1. Wings (Drawn first so they sit behind the body)
        w1 = self.canvas.create_oval(x+2, y-6, x+12, y+6, fill="#CBD5E1", outline="")
        w2 = self.canvas.create_oval(x+8, y-6, x+18, y+6, fill="#CBD5E1", outline="")

        # 2. Body (Golden amber)
        body = self.canvas.create_oval(x, y, x+20, y+14, fill="#F59E0B", outline="#000000", width=1.5)

        # 3. Stripes (Black)
        s1 = self.canvas.create_line(x+6, y+1, x+6, y+13, fill="#000000", width=2)
        s2 = self.canvas.create_line(x+12, y+1, x+12, y+13, fill="#000000", width=2)

        # Base velocity vector
        dx = random.uniform(-1.5, 1.5)
        dy = random.uniform(-1.5, 1.5)

        self.bees.append({
            'items': [w1, w2, body, s1, s2],
            'base_x': x,
            'base_y': y,
            'current_x': x,
            'current_y': y,
            'dx': dx,
            'dy': dy,
            'time': random.uniform(0, 100) # Randomize phase so they don't sync up
        })

    def animate(self):
        for bee in self.bees:
            # Progress the time for the sine wave flutter
            bee['time'] += 0.2

            # Calculate organic fluttering movement using trigonometry 
            flutter_x = math.cos(bee['time']) * 4
            flutter_y = math.sin(bee['time'] * 2) * 4

            # Update the base trajectory (where the bee is trying to go)
            bee['base_x'] += bee['dx']
            bee['base_y'] += bee['dy']

            # Bounce off walls based on the base trajectory
            if bee['base_x'] < 10 or bee['base_x'] > self.width - 30:
                bee['dx'] *= -1
            if bee['base_y'] < 10 or bee['base_y'] > self.height - 30:
                bee['dy'] *= -1

            # Calculate new absolute position (base trajectory + flutter)
            new_x = bee['base_x'] + flutter_x
            new_y = bee['base_y'] + flutter_y

            # Calculate the delta distance for the canvas to actually move the drawing
            move_x = new_x - bee['current_x']
            move_y = new_y - bee['current_y']

            # Update tracking variables
            bee['current_x'] = new_x
            bee['current_y'] = new_y

            # Move all graphical components of this bee
            for item in bee['items']:
                self.canvas.move(item, move_x, move_y)

        # 30ms refresh rate (~33 frames per second)
        self.root.after(30, self.animate)

    def create_login_frame(self):
        # Centered Login Box overlay
        self.login_frame = tk.Frame(self.root, bg="#1E293B", bd=0, highlightbackground="#334155", highlightthickness=1)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center", width=360, height=420)

        # Header Text
        title = tk.Label(self.login_frame, text="Secure Login", font=("Helvetica", 22, "bold"), bg="#1E293B", fg="#F8FAFC")
        title.pack(pady=(45, 30))

        # Input fields
        self.username_entry = self.create_input(self.login_frame, "Username", show="")
        self.password_entry = self.create_input(self.login_frame, "Password", show="*")

        # Login Button
        btn = tk.Button(self.login_frame, text="SIGN IN", font=("Helvetica", 11, "bold"),
                        bg="#F59E0B", fg="#0F172A", activebackground="#D97706", activeforeground="#0F172A",
                        bd=0, cursor="hand2", command=self.login_action)
        btn.pack(pady=35, fill="x", padx=45, ipady=10)

    def create_input(self, parent, placeholder, show=""):
        # Wrapper frame for the label and entry
        frame = tk.Frame(parent, bg="#1E293B")
        frame.pack(fill="x", padx=45, pady=10)

        # Small uppercase label
        lbl = tk.Label(frame, text=placeholder.upper(), font=("Helvetica", 8, "bold"), bg="#1E293B", fg="#94A3B8")
        lbl.pack(anchor="w")

        # The actual input box
        entry = tk.Entry(frame, font=("Helvetica", 12), bg="#0F172A", fg="#F8FAFC", insertbackground="#F8FAFC",
                         bd=0, highlightthickness=1, highlightcolor="#F59E0B", highlightbackground="#334155", show=show)
        entry.pack(fill="x", ipady=8, pady=(5, 0))
        return entry

    def login_action(self):
        # This function fires when you click "SIGN IN"
        user = self.username_entry.get()
        password = self.password_entry.get()
        
        # Replace this with your actual authentication logic
        print(f"Authentication triggered for user: '{user}'")
        print("Clearing fields...")
        self.username_entry.delete(0, 'end')
        self.password_entry.delete(0, 'end')

if __name__ == "__main__":
    root = tk.Tk()
    app = AnimatedLoginApp(root)
    root.mainloop()
