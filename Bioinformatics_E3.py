import tkinter as tk
from tkinter import filedialog, scrolledtext
from collections import Counter

def analyze_sequence(sequence):
    total = len(sequence)
    counts = Counter(sequence)

    # Alphabet (unique letters)
    alphabet = sorted(counts.keys())

    # Build result string
    result = "Alphabet: " + " ".join(alphabet) + "\n\nFrequencies:\n"
    for base in alphabet:
        percentage = (counts[base] / total) * 100
        result += f"{base}: {percentage:.2f}%\n"
    return result

def open_fasta():
    file_path = filedialog.askopenfilename(
        filetypes=[("FASTA files", "*.fasta *.fa"), ("All files", "*.*")]
    )
    if file_path:
        with open(file_path, "r") as f:
            lines = f.readlines()
            header = lines[0].strip()
            sequence = "".join(line.strip() for line in lines[1:])

        result = f"Header: {header}\n\n" + analyze_sequence(sequence)
        output_box.delete(1.0, tk.END)  # clear previous text
        output_box.insert(tk.END, result)

# GUI setup
root = tk.Tk()
root.title("FASTA Analyzer")

frame = tk.Frame(root)
frame.pack(pady=10)

open_button = tk.Button(frame, text="Choose FASTA File", command=open_fasta)
open_button.pack()

output_box = scrolledtext.ScrolledText(root, width=60, height=20)
output_box.pack(pady=10)

root.mainloop()
