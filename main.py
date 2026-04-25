# main.py
# ==========================================
# Grafiskt gränssnitt för inventärsystemet

import tkinter as tk
from tkinter import ttk, messagebox
from inventar import*


class InventarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mataffär – Inventärsystem 🛒")
        self.root.geometry("800x600")
        self.root.config(bg="#f4f4f4")

        # Skapa inventär-objekt
        self.inventar = Inventar()

        # Bygg användargränssnittet
        self.skapa_gui()

    def skapa_gui(self):
        """Bygger hela GUI:t."""
        titel = tk.Label(
            self.root,
            text="Inventärsystem för Mataffär",
            bg="#007acc",
            fg="white",
            font=("Arial", 18, "bold"),
            pady=10
        )
        titel.pack(fill=tk.X)

        formram = tk.Frame(self.root, bg="#f4f4f4")
        formram.pack(pady=15)

        # --- Inmatningsfält ---
        tk.Label(formram, text="Kategori:", bg="#f4f4f4").grid(row=0, column=0, sticky="w")
        self.kategori_var = tk.StringVar()
        self.kategori_meny = ttk.Combobox(
            formram, textvariable=self.kategori_var, width=25,
            values=[
                "Mejeriprodukter",
                "Frukt och Grönt",
                "Färskvaror",
                "Djupfryst",
                "Drycker",
                "Övrigt",
            ]
        )
        self.kategori_meny.grid(row=0, column=1, padx=10, pady=5)
        self.kategori_meny.current(0)

        tk.Label(formram, text="Produktnamn:", bg="#f4f4f4").grid(row=1, column=0, sticky="w")
        self.namn_var = tk.StringVar()
        tk.Entry(formram, textvariable=self.namn_var, width=30).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(formram, text="Pris (kr):", bg="#f4f4f4").grid(row=2, column=0, sticky="w")
        self.pris_var = tk.StringVar()
        tk.Entry(formram, textvariable=self.pris_var, width=30).grid(row=2, column=1, padx=10, pady=5)

        tk.Label(formram, text="Antal:", bg="#f4f4f4").grid(row=3, column=0, sticky="w")
        self.antal_var = tk.StringVar()
        tk.Entry(formram, textvariable=self.antal_var, width=30).grid(row=3, column=1, padx=10, pady=5)

        # --- Knapp: Lägg till produkt ---
        tk.Button(
            formram, text="Lägg till produkt",
            bg="#007acc", fg="white",
            width=20, command=self.lagg_till_produkt
        ).grid(row=4, column=0, columnspan=2, pady=10)

        # --- Tabell (TreeView) ---
        self.tabell = ttk.Treeview(
            self.root,
            columns=("Kategori", "Produkt", "Pris", "Antal", "Kvar"),
            show="headings", height=12
        )
        self.tabell.pack(padx=10, pady=20, fill=tk.BOTH, expand=True)

        for kolumn in ("Kategori", "Produkt", "Pris", "Antal", "Kvar"):
            self.tabell.heading(kolumn, text=kolumn)
            self.tabell.column(kolumn, anchor="center", width=130)

        # --- Knapp: Beräkna totalvärde ---
        tk.Button(
            self.root,
            text="Beräkna totalt värde",
            bg="#28a745", fg="white",
            font=("Arial", 12, "bold"),
            command=self.visa_total
        ).pack(pady=10)

    # ==== LOGIK ====

    def lagg_till_produkt(self):
        """Lägger till en ny produkt via GUI."""
        kategori = self.kategori_var.get()
        namn = self.namn_var.get()
        pris = self.pris_var.get()
        antal = self.antal_var.get()

        if not namn or not pris or not antal:
            messagebox.showwarning("Fel", "Fyll i alla fält innan du lägger till.")
            return

        try:
            pris = float(pris)
            antal = int(antal)
        except ValueError:
            messagebox.showerror("Fel", "Pris och antal måste vara siffror.")
            return

        # Lägg till i inventären
        self.inventar.lagg_till_produkt(kategori, namn, pris, antal)
        self.uppdatera_tabell()

        # Rensa inmatning
        self.namn_var.set("")
        self.pris_var.set("")
        self.antal_var.set("")

    def uppdatera_tabell(self):
        """Uppdaterar TreeView-tabellen med aktuella produkter."""
        for item in self.tabell.get_children():
            self.tabell.delete(item)

        data = self.inventar.hamta_inventarier()
        for kategori, produkter in data.items():
            for p in produkter:
                self.tabell.insert(
                    "", tk.END,
                    values=(kategori, p["namn"], f"{p['pris']:.2f}", p["antal"], p["kvar"])
                )

    def visa_total(self):
        """Visar totalt lagervärde."""
        total = self.inventar.berakna_total_varde()
        messagebox.showinfo("Totalt värde", f"Totalt lagervärde: {total:.2f} kr")


if __name__ == "__main__":
    root = tk.Tk()
    app = InventarApp(root)
    root.mainloop()
