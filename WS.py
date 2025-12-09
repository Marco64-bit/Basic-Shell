import os
import subprocess
import tkinter as tk

def parse_command(command):
    parts = command.strip().split()
    cmd, *args = parts
    return cmd, args

def execute_command(event):
    global current_directory, input_field, output_label, command_history, history_index

    command = input_field.get().strip()
    input_field.delete(0, tk.END)

    if not command:
        return

    command_history.append(command)
    history_index = len(command_history)

    output_label.configure(state="normal")
    output_label.insert("end", f"{current_directory}> {command}\n")

    cmd, args = parse_command(command)

    if cmd == "cd":
        if args:
            try:
                os.chdir(args[0])
                current_directory = os.getcwd()
            except Exception as e:
                output_label.insert("end", f"Error: {e}\n")
        else:
            output_label.insert("end", "Error: Missing argument\n")
    elif cmd == "exit":
        root.destroy()
    elif cmd == "cls":
        output_label.delete("1.0", "end")
    elif cmd in ("ipconfig", "ping", "nslookup"):
        try:
            result = subprocess.check_output([cmd, *args], text=True)
            output_label.insert("end", result)
        except Exception as e:
            output_label.insert("end", f"Error: {e}\n")
    elif cmd == "mkdir":
        if args:
            try:
                os.makedirs(args[0])
            except Exception as e:
                output_label.insert("end", f"Error: {e}\n")
        else:
            output_label.insert("end", "Error: Missing argument\n")
    elif cmd == "rmdir":
        if args:
            try:
                os.rmdir(args[0])
            except Exception as e:
                output_label.insert("end", f"Error: {e}\n")
        else:
            output_label.insert("end", "Error: Missing argument\n")
    elif cmd == "dir":
        try:
            files = os.listdir(current_directory)
            for file in files:
                output_label.insert("end", f"{file}\n")
        except Exception as e:
            output_label.insert("end", f"Error: {e}\n")
    elif "|" in command:
        try:
            commands = [c.strip().split() for c in command.split("|")]
            process_chain = None

            for cmd_args in commands:
                if process_chain is None:
                    process_chain = subprocess.Popen(cmd_args, stdout=subprocess.PIPE, text=True)
                else:
                    process_chain = subprocess.Popen(cmd_args, stdin=process_chain.stdout, stdout=subprocess.PIPE, text=True)

            output, _ = process_chain.communicate()
            output_label.insert("end", output)
        except Exception as e:
            output_label.insert("end", f"Error: {e}\n")
    elif "&" in command:
        try:
            subprocess.Popen(command[:-1].strip().split(), text=True)
            output_label.insert("end", "Process running in background\n")
        except Exception as e:
            output_label.insert("end", f"Error: {e}\n")
    elif cmd == "echo":
        try:
            if ">" in command:
                parts = command.split(">")
                if len(parts) == 2:
                    content = parts[0].replace("echo", "").strip()
                    file_name = parts[1].strip()
                    with open(file_name, "w") as f:
                        f.write(content)
                else:
                    output_label.insert("end", "Error: Invalid syntax for 'echo' command.\n")
            else:
                output_label.insert("end", f"{' '.join(args)}\n")
            return
        except Exception as e:
            output_label.insert("end", f"Error handling 'echo' command: {e}\n")
            return
    elif cmd == "del":
        if args:
            try:
                os.remove(args[0])
            except Exception as e:
                output_label.insert("end", f"Error: {e}\n")
        else:
            output_label.insert("end", "Error: Missing argument\n")
    else:
        try:
            result = subprocess.check_output([cmd, *args], text=True)
            output_label.insert("end", result)
        except FileNotFoundError:
            output_label.insert("end", f"Command not found: {cmd}\n")
        except Exception as e:
            output_label.insert("end", f"Error: {e}\n")

    output_label.insert("end", f"{current_directory}> ")
    output_label.see("end")
    output_label.configure(state="disabled")

def navigate_history(event):
    global history_index
    if event.keysym == "Up":
        if history_index > 0:
            history_index -= 1
            input_field.delete(0, tk.END)
            input_field.insert(0, command_history[history_index])
    elif event.keysym == "Down":
        if history_index < len(command_history) - 1:
            history_index += 1
            input_field.delete(0, tk.END)
            input_field.insert(0, command_history[history_index])
        else:
            input_field.delete(0, tk.END)

def create_gui():
    global output_label, input_field, current_directory, root, command_history, history_index

    current_directory = os.getcwd()
    command_history = []
    history_index = 0

    root = tk.Tk()
    root.title("Windows Command Prompt")
    root.geometry("800x600")
    root.configure(bg="black")

    output_frame = tk.Frame(root, bg="black")
    output_frame.pack(fill="both", expand=True)

    output_label = tk.Text(
        output_frame,
        font=("Courier", 12),
        fg="white",
        bg="black",
        wrap="none",
        state="disabled",
        bd=0,
        highlightthickness=0
    )
    output_label.pack(side="left", fill="both", expand=True)

    scrollbar = tk.Scrollbar(output_frame, command=output_label.yview, bg="black")
    scrollbar.pack(side="right", fill="y")
    output_label.configure(yscrollcommand=scrollbar.set)

    output_label.configure(state="normal")
    output_label.insert("end", f"{current_directory}> ")
    output_label.configure(state="disabled")

    input_field = tk.Entry(
        root,
        font=("Courier", 12),
        fg="white",
        bg="black",
        insertbackground="white",
        bd=0,
        highlightthickness=0
    )
    input_field.pack(fill="x", padx=10, pady=(0, 10))
    input_field.bind("<Return>", execute_command)
    input_field.bind("<Up>", navigate_history)
    input_field.bind("<Down>", navigate_history)
    input_field.focus_set()

    root.mainloop()

if __name__ == "__main__":
    create_gui()
