import requests
from bs4 import BeautifulSoup
from fpdf import FPDF
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog

def scrape_and_save_pdf():
    url = url_entry.get()

    if not url.startswith("http"):
        messagebox.showerror("Invalid URL", "Please enter a valid URL starting with http or https")
        return

    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        paragraphs = soup.find_all('p')
        content = "\n\n".join(p.get_text() for p in paragraphs if p.get_text().strip())

        if not content.strip():
            messagebox.showwarning("No Content", "Couldn't find any paragraph text to save.")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])

        if save_path:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_auto_page_break(auto=True, margin=15)
            pdf.set_font("Arial", size=12)

            for line in content.split('\n'):
                pdf.multi_cell(0, 10, line)

            pdf.output(save_path)
            messagebox.showinfo("Success", f"PDF saved successfully at:\n{save_path}")

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{str(e)}")

# ------------------------------
# 🎨 GUI Setup
# ------------------------------

app = tk.Tk()
app.title("Web Scraper to PDF")
app.geometry("500x200")
app.resizable(False, False)

tk.Label(app, text="Enter URL to scrape:", font=("Arial", 12)).pack(pady=10)

url_entry = tk.Entry(app, width=60, font=("Arial", 11))
url_entry.pack(pady=5)

tk.Button(app, text="Scrape & Save as PDF", command=scrape_and_save_pdf, font=("Arial", 12), bg="#4CAF50", fg="white").pack(pady=20)

app.mainloop()
