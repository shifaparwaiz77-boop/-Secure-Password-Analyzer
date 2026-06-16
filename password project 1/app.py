import hashlib
import re
import tkinter as tk
from tkinter import messagebox,ttk
import requests

def check_local_strength(password):
    score = 0
    feedback =[]
    if len(password) >=12:
        score +=2
    elif len(password) >=8:
        score +=1
    else:
        feedback.append("Must be at least 8 characters long")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Missing an Uppercase letter (A-Z).")
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Missing a Lowercase letter (a-z).")
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Missing a Number (0-9).")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Missing a Special character (!@#$%^&*etc.).")
    return min(score, 5), feedback
def check_pwend_api(password):
    sha1_password = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    try:
        res = requests.get(url, timeout=5)
        if res.status_code != 200:
            return 0
    except requests.exceptions.RequestException:
        return 0
    for line in res.text.splitlines():
        target_suffix, count = line.split(":")
        if target_suffix == suffix:
            return int(count)
    return 0

def analyze_password():
    password = password_entry.get().strip()
    if not password:
        messagebox.showwarning("Warning", "Please enter a password to test first!")
        return
    score, feedback = check_local_strength(password)
    breach_count = check_pwend_api(password)
    score_label.config(text=f"Score: {score}/5 Stars")
    if score >= 4:
        status_label.config(text="Status: Strong", fg="green")
    else:
        status_label.config(text="Status: Weak", fg="red")
    feedback_text.config(state=tk.NORMAL)
    feedback_text.delete("1.0", tk.END)
    if feedback:
        feedback_text.insert(tk.END, "Improvements Needed:\n" + "\n".join(feedback) + "\n\n")
    else:
        feedback_text.insert(tk.END, "Excellent! Password meets all local complexity rules.\n\n")
    if breach_count > 0:
        feedback_text.insert(tk.END, "BREACH Intelligence Report:\n")
        feedback_text.insert(tk.END, f"Compromised!\nThis password appeared {breach_count:,} times in public data breaches.\nNever use this password!\n")
    else:
        feedback_text.insert(tk.END, "Clean!\nThis password was not found in any public database leaks.\n")
    feedback_text.config(state=tk.DISABLED)
root = tk.Tk()
root.title("ShieldCheck - Password Analyzer")
root.geometry("480x525")
root.configure(bg="#1a1a1a")

title_label = tk.Label(root, text="Secure Password Analyzer", font=("Arial", 22, "bold"), bg="#1a1a1a", fg="#00ff00")
title_label.pack(pady=15)
subtitle_label = tk.Label(root, text="Secure password strength & breach analyzer", font=("Arial", 12), bg="#1a1a1a", fg="#00ff00")
subtitle_label.pack(pady=2)

entry_frame = tk.Frame(root, bg="#1a1a1a")
entry_frame.pack(pady=15)
input_lbl = tk.Label(entry_frame, text="Enter password:", font=("Arial", 12), bg="#1a1a1a", fg="#00ff00")
input_lbl.pack(side=tk.LEFT, padx=5)
password_entry = tk.Entry(entry_frame, font=("Arial", 12), show="*", width=30, bg="#2a2a2a", fg="#00ff00", insertbackground="#00ff00", bd=2, relief="flat")
password_entry.pack(pady=5, ipady=4)

def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        toggle_btn.config(text="hide")
    else:
        password_entry.config(show="*")
        toggle_btn.config(text="show")

toggle_btn = tk.Button(entry_frame, text="show", command=toggle_password, bg="#2a2a2a", fg="#00ff00", font=("Arial", 10), relief="flat")
toggle_btn.place(x=310, y=26)

check_btn = tk.Button(root, text="Analyze Security", font=("Arial", 12, "bold"), bg="#2a2a2a", fg="#00ff00", activebackground="#2a2a2a", activeforeground="#00ff00", relief="flat", width=25, command=analyze_password)
check_btn.pack(pady=10, ipady=5)
result_frame = tk.LabelFrame(root, text="Analysis Report", font=("Arial", 10, "bold"), bg="#1a1a1a", fg="#00ff00", bd=1, relief="solid")
result_frame.pack(pady=15, padx=20, fill="both", expand=True)
score_label = tk.Label(result_frame, text="Score: -", font=("Arial", 12, "bold"), bg="#1a1a1a", fg="#00ff00")
score_label.pack(anchor="w", padx=15, pady=2)
status_label = tk.Label(result_frame, text="Status: -", font=("Arial", 11, "bold"), bg="#1a1a1a", fg="#00ff00")
status_label.pack(anchor="w", padx=15, pady=2)
feedback_text = tk.Text(result_frame, font=("Arial", 10), height=8, bg="#2a2a2a", fg="#00ff00", bd=0, padx=10, state=tk.DISABLED)
feedback_text.pack(fill="both", expand=True)
root.mainloop()