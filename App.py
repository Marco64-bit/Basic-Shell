import tkinter as tk
import subprocess

def start_ws():
  subprocess.Popen(["python", "WS.py"])

def start_us():
  subprocess.Popen(["python", "US.py"])

def create_gui(width=801, height=599):
  root = tk.Tk()
  root.title("Terminal Selector")
  root.geometry(f"{width}x{height}")
  root.configure(bg="black")

  welcome_label = tk.Label(
      root,
      text="Welcome to the Terminal Selector!",
      font=("Arial", 18, "bold"),
      fg="white",
      bg="black",
      padx=20,
      pady=20
  )
  welcome_label.pack()

  instruction_label = tk.Label(
      root,
      text="This app allows you to easily launch either the Windows Command Prompt or the Ubuntu Terminal.",
      font=("Arial", 12),
      fg="white",
      bg="black",
      padx=20,
      pady=10
  )
  instruction_label.pack()

  instruction_label = tk.Label(
      root,
      text="Click the corresponding button below to start your desired terminal:",
      font=("Arial", 12),
      fg="white",
      bg="black",
      padx=20,
      pady=10
  )
  instruction_label.pack()

  ws_button = tk.Button(
      root,
      text="Start Windows Command Prompt",
      command=start_ws,
      fg="white",
      bg="gray",
      font=("Arial", 14),
      padx=20,
      pady=10
  )
  ws_button.pack(pady=20)

  us_button = tk.Button(
      root,
      text="Start Ubuntu Terminal",
      command=start_us,
      fg="white",
      bg="gray",
      font=("Arial", 14),
      padx=20,
      pady=10
  )
  us_button.pack(pady=20)

  root.mainloop()

if __name__ == "__main__":
  create_gui()