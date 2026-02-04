# Auftrag Währungen umrechnen Github GUI

import tkinter as tk
from tkinter import ttk

class CurrencyConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Währungsrechner")
        self.root.geometry("400x300")
        
        # Wechselkurse (feste Werte für Beispiel)
        self.rates = {
            'EUR': 1.0,
            'USD': 1.09,
            'JPY': 158.45,
            'SEK': 11.42,
            'GBP': 0.85
        }
        
        # GUI
        # Eingabe Betrag
        tk.Label(root, text="Betrag:").grid(row=0, column=0, padx=10, pady=10)
        self.amount_entry = tk.Entry(root)
        self.amount_entry.grid(row=0, column=1, padx=10, pady=10)
        self.amount_entry.insert(0, "100")
        
        # Von Währung
        tk.Label(root, text="Von Währung:").grid(row=1, column=0, padx=10, pady=10)
        self.from_currency = ttk.Combobox(root, values=list(self.rates.keys()))
        self.from_currency.grid(row=1, column=1, padx=10, pady=10)
        self.from_currency.set('EUR')
        
        # Zu Währung
        tk.Label(root, text="Zu Währung:").grid(row=2, column=0, padx=10, pady=10)
        self.to_currency = ttk.Combobox(root, values=list(self.rates.keys()))
        self.to_currency.grid(row=2, column=1, padx=10, pady=10)
        self.to_currency.set('USD')
        
        # Ergebnis Label
        self.result_label = tk.Label(root, text="Ergebnis: ", font=("Arial", 12))
        self.result_label.grid(row=4, column=0, columnspan=2, pady=20)
        
        # Berechnen Button
        calc_button = tk.Button(root, text="Berechnen", command=self.calculate, 
                               bg="lightblue", height=2, width=15)
        calc_button.grid(row=3, column=0, columnspan=2, pady=10)
    
    def calculate(self):
        try:
            amount = float(self.amount_entry.get())
            from_curr = self.from_currency.get()
            to_curr = self.to_currency.get()
            
            # Umrechnung
            result = amount * (self.rates[to_curr] / self.rates[from_curr])
            
            self.result_label.config(
                text=f"Ergebnis: {result:.2f} {to_curr}"
            )
        except ValueError:
            self.result_label.config(text="Bitte gültige Zahl eingeben!")
        except KeyError:
            self.result_label.config(text="Bitte Währung auswählen!")

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyConverter(root)
    root.mainloop()