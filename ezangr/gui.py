import os
import subprocess
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from .core import solve


def run_solver(binary_path, use_stdin, input_len,
               find_mode, find_value,
               avoid_str, avoid_addr_str):
    find_str = None
    find_addr = None

    if find_mode == "str":
        if not find_value:
            raise ValueError("Find string is empty.")
        find_str = find_value.encode()
    else:
        if not find_value:
            raise ValueError("Find address is empty.")
        try:
            find_addr = int(find_value, 0)  
        except ValueError:
            raise ValueError("Find address must be an integer (dec or 0xHEX).")

    avoid_addr = None
    if avoid_str and avoid_addr_str:
        raise ValueError("Please specify only one of 'Avoid string' or 'Avoid address'.")

    if avoid_addr_str:
        try:
            avoid_addr = int(avoid_addr_str, 0)
        except ValueError:
            raise ValueError("Avoid address must be an integer (dec or 0xHEX).")

    res = solve(
        binary_path=binary_path,
        use_stdin=use_stdin,
        input_len=input_len,
        find_str=find_str,
        avoid_str=avoid_str.encode() if avoid_str else None,
        find_addr=find_addr,
        avoid_addr=avoid_addr,
    )

    return res


def build_gui():
    root = tk.Tk()
    root.title("ez-angr GUI")

    top = ttk.Frame(root, padding=8)
    top.grid(row=0, column=0, sticky="ew")
    top.columnconfigure(1, weight=1)

    ttk.Label(top, text="Binary:").grid(row=0, column=0, sticky="w")

    binary_var = tk.StringVar()
    binary_entry = ttk.Entry(top, textvariable=binary_var)
    binary_entry.grid(row=0, column=1, sticky="ew", padx=(4, 4))

    def browse_binary():
        path = filedialog.askopenfilename(title="Select binary")
        if path:
            binary_var.set(path)

    ttk.Button(top, text="Browse", command=browse_binary).grid(row=0, column=2, padx=(4, 0))

    cfg = ttk.LabelFrame(root, text="Input configuration", padding=8)
    cfg.grid(row=1, column=0, sticky="ew", padx=8, pady=(0, 4))
    cfg.columnconfigure(1, weight=1)

    input_source = tk.StringVar(value="stdin")
    ttk.Label(cfg, text="Source:").grid(row=0, column=0, sticky="w")

    ttk.Radiobutton(cfg, text="stdin", variable=input_source, value="stdin").grid(
        row=0, column=1, sticky="w"
    )
    ttk.Radiobutton(cfg, text="argv[1]", variable=input_source, value="argv").grid(
        row=0, column=2, sticky="w"
    )

    ttk.Label(cfg, text="Input length:").grid(row=1, column=0, sticky="w", pady=(4, 0))
    input_len_var = tk.StringVar(value="32")
    ttk.Entry(cfg, textvariable=input_len_var, width=8).grid(
        row=1, column=1, sticky="w", pady=(4, 0)
    )

    success = ttk.LabelFrame(root, text="Success condition (required)", padding=8)
    success.grid(row=2, column=0, sticky="ew", padx=8, pady=(0, 4))
    success.columnconfigure(1, weight=1)

    find_mode = tk.StringVar(value="str")

    ttk.Radiobutton(success, text="By stdout string", variable=find_mode, value="str").grid(
        row=0, column=0, sticky="w"
    )
    find_str_var = tk.StringVar(value="SUCCESS")
    ttk.Entry(success, textvariable=find_str_var).grid(row=0, column=1, sticky="ew", padx=(4, 0))

    ttk.Radiobutton(success, text="By address", variable=find_mode, value="addr").grid(
        row=1, column=0, sticky="w", pady=(4, 0)
    )
    find_addr_var = tk.StringVar()
    ttk.Entry(success, textvariable=find_addr_var).grid(
        row=1, column=1, sticky="ew", padx=(4, 0), pady=(4, 0)
    )

    avoid = ttk.LabelFrame(root, text="Avoid condition (optional)", padding=8)
    avoid.grid(row=3, column=0, sticky="ew", padx=8, pady=(0, 4))
    avoid.columnconfigure(1, weight=1)

    ttk.Label(avoid, text="Avoid string:").grid(row=0, column=0, sticky="w")
    avoid_str_var = tk.StringVar()
    ttk.Entry(avoid, textvariable=avoid_str_var).grid(row=0, column=1, sticky="ew", padx=(4, 0))

    ttk.Label(avoid, text="Avoid address:").grid(row=1, column=0, sticky="w", pady=(4, 0))
    avoid_addr_var = tk.StringVar()
    ttk.Entry(avoid, textvariable=avoid_addr_var).grid(
        row=1, column=1, sticky="ew", padx=(4, 0), pady=(4, 0)
    )

    btn_frame = ttk.Frame(root, padding=8)
    btn_frame.grid(row=4, column=0, sticky="ew")
    btn_frame.columnconfigure(0, weight=1)

    output = tk.Text(root, height=18, wrap="word")
    output.grid(row=5, column=0, sticky="nsew", padx=8, pady=(0, 8))
    root.rowconfigure(5, weight=1)

    scroll = ttk.Scrollbar(root, orient="vertical", command=output.yview)
    scroll.grid(row=5, column=1, sticky="ns", pady=(0, 8))
    output["yscrollcommand"] = scroll.set

    def append_output(text):
        output.configure(state="normal")
        output.insert("end", text + "\n")
        output.see("end")
        output.configure(state="disabled")

    def on_solve():
        output.configure(state="normal")
        output.delete("1.0", "end")
        output.configure(state="disabled")

        binary_path = binary_var.get().strip()
        if not binary_path:
            messagebox.showerror("Error", "Please choose a binary.")
            return

        if not os.path.exists(binary_path):
            messagebox.showerror("Error", f"Binary not found:\n{binary_path}")
            return

        try:
            input_len = int(input_len_var.get())
            if input_len <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Input length must be a positive integer.")
            return

        use_stdin = (input_source.get() == "stdin")
        mode = find_mode.get()
        find_value = find_str_var.get().strip() if mode == "str" else find_addr_var.get().strip()

        avoid_str = avoid_str_var.get().strip() or None
        avoid_addr = avoid_addr_var.get().strip() or None

        try:
            res = run_solver(
                binary_path=binary_path,
                use_stdin=use_stdin,
                input_len=input_len,
                find_mode=mode,
                find_value=find_value,
                avoid_str=avoid_str,
                avoid_addr_str=avoid_addr,
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        if not res.found:
            append_output("[-] No solution found.")
            return

        append_output("[+] Solution bytes: " + repr(res.solution))
        append_output("[+] Length: " + str(len(res.solution)))
        try:
            as_text = res.solution.decode("latin-1", errors="ignore")
        except Exception:
            as_text = "<decode error>"
        append_output("[+] As text: " + as_text)

        append_output("\n[+] angr simulated stdout:")
        try:
            sim_out = res.stdout.decode("utf-8", errors="ignore")
        except Exception:
            sim_out = repr(res.stdout)
        append_output(sim_out)

        append_output("\n[+] Running real binary with same input...")
        try:
            proc = subprocess.run(
                [binary_path],
                input=res.solution,
                capture_output=True,
            )
            real_out = proc.stdout.decode("utf-8", errors="ignore")
            append_output(real_out)
        except OSError as e:
            append_output(f"[!] Could not run binary on this system: {e}")

    ttk.Button(btn_frame, text="Solve", command=on_solve).grid(
        row=0, column=0, sticky="w"
    )
    ttk.Button(btn_frame, text="Quit", command=root.destroy).grid(
        row=0, column=1, sticky="e", padx=(8, 0)
    )

    return root


def main():
    root = build_gui()
    root.mainloop()

