import tkinter as tk
def farenheit_to_celsius():
  # Convert fahrenheit to celsius and show result
  fahrenheit = float(ent_temperature.get())
  celsius = round((fahrenheit - 32) * 5/9, 2)
  lbl_result["text"] = f"{celsius} \N{DEGREE CELSIUS}"

window = tk.Tk()
window.title("Temperature Converter")
window.resizable(width=False, height=False)

# Create a frame for the entry and label
frm_entry = tk.Frame(master=window)

# Create the temperature entry widget
ent_temperature = tk.Entry(master=frm_entry, width=10)

# Create the fahrenheit label
lbl_temp = tk.Label (master = frm_entry, text="\N{DEGREE FAHRENHEIT}")

# Create Arrange entry and label in frame
ent_temperature.grid(row=0, column=0, sticky="e")
lbl_temp.grid(row=0, column=1, sticky="w")

# Create the conversion button
btn_convert = tk.Button(
  master=window,
  text="\N{RIGHTWARDS BLACK ARROW}",
  command=farenheit_to_celsius
)

# Create result label
lbl_result = tk.Label(master=window, text="\N{DEGREE CELSIUS}")

# Arrange widgets in the window
frm_entry.grid(row=0, column=0, padx=10),
btn_convert.grid(row=0, column=1, pady=10)
lbl_result.grid(row=0, column=2, padx=10)

# Start the application
window.mainloop()