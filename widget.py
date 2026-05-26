import tkinter as tk
from tkinter import ttk
import psutil
import time
import threading

class CyberpunkWidget:
    def __init__(self, root):
        self.root = root
        self.root.title("CP-Speed-HUD")
        self.root.geometry("200x100")
        self.root.overrideredirect(True)  # Frameless
        self.root.attributes("-topmost", True)  # Always on top
        self.root.configure(bg="#000000")
        
        # Make it draggable
        self.root.bind("<ButtonPress-1>", self.start_move)
        self.root.bind("<ButtonRelease-1>", self.stop_move)
        self.root.bind("<B1-Motion>", self.do_move)
        
        # Cyberpunk UI Elements
        self.label_title = tk.Label(root, text="NET_HUD_v1.0", fg="#00FF00", bg="#000000", font=("Courier", 8, "bold"))
        self.label_title.pack(pady=2)
        
        self.label_dl = tk.Label(root, text="DL: 0.00 Mbps", fg="#00FFFF", bg="#000000", font=("Courier", 10, "bold"))
        self.label_dl.pack()
        
        self.label_ul = tk.Label(root, text="UL: 0.00 Mbps", fg="#FF00FF", bg="#000000", font=("Courier", 10, "bold"))
        self.label_ul.pack()
        
        self.btn_quit = tk.Button(root, text="[X]", command=root.quit, fg="#FF0000", bg="#000000", bd=0, font=("Courier", 8))
        self.btn_quit.place(x=180, y=0)

        self.prev_io = psutil.net_io_counters()
        self.prev_time = time.time()
        
        self.update_speed()

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def stop_move(self, event):
        self.x = None
        self.y = None

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def update_speed(self):
        curr_io = psutil.net_io_counters()
        curr_time = time.time()
        
        interval = curr_time - self.prev_time
        if interval > 0:
            bytes_sent = curr_io.bytes_sent - self.prev_io.bytes_sent
            bytes_recv = curr_io.bytes_recv - self.prev_io.bytes_recv
            
            dl_speed = (bytes_recv / interval) * 8 / 1_000_000
            ul_speed = (bytes_sent / interval) * 8 / 1_000_000
            
            self.label_dl.config(text=f"DL: {dl_speed:.2f} Mbps")
            self.label_ul.config(text=f"UL: {ul_speed:.2f} Mbps")
            
            self.prev_io = curr_io
            self.prev_time = curr_time
            
        self.root.after(1000, self.update_speed)

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberpunkWidget(root)
    root.mainloop()
