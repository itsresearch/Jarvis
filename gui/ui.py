import tkinter as tk
import threading
import asyncio
from utils.speaker import speak

def show_gui(listen_command_func, process_command_func):
    """Show a minimal Tkinter GUI for feedback."""
    root = tk.Tk()
    root.title("Jarvis Assistant")
    root.geometry("300x150")
    root.config(bg="black")
    label = tk.Label(root, text="Listening...", fg="green", bg="black", font=("Arial", 20))
    label.pack(pady=30)
    dots = ["", ".", "..", "..."]
    index = 0

    def animate():
        nonlocal index
        label.config(text="Listening" + dots[index % len(dots)])
        index += 1
        root.after(500, animate)

    async def handle_command():
        command = await listen_command_func()  # Use passed function
        if command:
            await process_command_func(command)  # Use passed function
        root.after(500, lambda: asyncio.run(handle_command()))

    animate()
    threading.Thread(target=lambda: asyncio.run(handle_command()), daemon=True).start()
    root.mainloop()