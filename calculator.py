import tkinter as tk

# --- Functionality (මෙය කලින් වගේමයි) ---
def button_click(number):
    current = entry.get()
    # කලින් "42" තිබුනොත් ඒක අයින් කරලා අලුත් එක දාන්න
    if current == "42":
        entry.delete(0, tk.END)
        current = ""
    entry.insert(tk.END, str(number))

def button_clear():
    entry.delete(0, tk.END)

def button_equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# --- UI Setup (Updated to match image_2.png for professional look) ---
root = tk.Tk()
root.title("Professional Calculator")
root.geometry("380x520")
# Soft Grey background to allow shadows to pop
root.configure(bg="#D9E2EC") 

# 1. Input Screen (Neumorphic recessed effect simulated with border)
entry = tk.Entry(root, width=16, font=("Arial", 32, "bold"),
                 borderwidth=5, relief="sunken", justify="right",
                 bg="#E1E9F0", fg="#19398A", # Soft blue text
                 insertbackground="#19398A")
entry.grid(row=0, column=0, columnspan=4, padx=20, pady=30, sticky="nsew")
entry.insert(0, "42") # Pre-fill matching image example

# 2. Button Styling Configurations (Neumorphic Sim)
# Common config for all buttons
base_config = {
    'font': ('Arial', 16, 'bold'),
    'borderwidth': 1,
    'relief': 'raised', # Gives the basic popping out effect
    'padx': 15,
    'pady': 20,
    'activebackground': '#F0F0F0' # Light press color
}

# Specific configs for color categories
# Numbers (White, dark blue text) - Keys 0-9, .
number_config = {**base_config, 'bg': '#FFFFFF', 'fg': '#19398A'}

# General Functions (Dark Blue, white text) - /, *, -, +
func_config = {**base_config, 'bg': '#19398A', 'fg': '#FFFFFF'}

# Special '=' (Dark Blue, white text, slightly different font weight)
equal_config = {**base_config, 'bg': '#19398A', 'fg': '#FFFFFF'}

# Special 'C' (Copper/Gold, white text)
clear_config = {**base_config, 'bg': '#C69C6D', 'fg': '#FFFFFF'}

# බොත්තම් පෙළගැස්ම
buttons = [
    ('C', 1, 0, clear_config), ('/', 1, 1, func_config), ('*', 1, 2, func_config), ('-', 1, 3, func_config),
    ('7', 2, 0, number_config), ('8', 2, 1, number_config), ('9', 2, 2, number_config), ('+', 2, 3, func_config),
    ('4', 3, 0, number_config), ('5', 3, 1, number_config), ('6', 3, 2, number_config),
    ('1', 4, 0, number_config), ('2', 4, 1, number_config), ('3', 4, 2, number_config), ('=', 4, 3, equal_config),
    ('0', 5, 0, number_config), ('.', 5, 1, number_config)
]

# 3. Create and grid buttons with specific neumorphic simulation
for button_data in buttons:
    text = button_data[0]
    row = button_data[1]
    col = button_data[2]
    config = button_data[3]

    # Command mapping
    if text == '=':
        cmd = button_equal
        # Rowspan for '=' matching image_2.png
        btn = tk.Button(root, text=text, **config, command=cmd)
        btn.grid(row=row, column=col, rowspan=2, sticky="nsew", padx=6, pady=6)
    elif text == 'C':
        cmd = button_clear
        btn = tk.Button(root, text=text, **config, command=cmd)
        btn.grid(row=row, column=col, sticky="nsew", padx=6, pady=6)
    else:
        cmd = lambda t=text: button_click(t)
        btn = tk.Button(root, text=text, **config, command=cmd)
        btn.grid(row=row, column=col, sticky="nsew", padx=6, pady=6)

    # Simulation of Neumorphic Shadow:
    # We use the highlightthickness and highlightbackground to fake a soft, single shadow.
    # A true neumorphism effect requires complex canvas drawing not possible with simple tk.Button.
    # But this border gives a professional, integrated look.
    btn.configure(highlightthickness=2, highlightbackground="#D9E2EC", highlightcolor="#D9E2EC")

# 4. Grid configuration for scaling
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()