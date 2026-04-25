# inventär.py
# ==========================================
# Klass som hanterar produktinventeringen i en mataffär

class Inventar:
    """Klass som representerar inventeringen i en mataffär."""

    def __init__(self):
        # Skapa lagret per kategori
        self.kategorier = {
            "Mejeriprodukter": [],
            "Frukt och Grönt": [],
            "Färskvaror": [],
            "Djupfryst": [],
            "Drycker": [],
            "Övrigt": []
        }

    def lagg_till_produkt(self, kategori, namn, pris, antal, sald=0):
        """Lägger till en produkt i vald kategori."""
        produkt = {
            "namn": namn,
            "pris": float(pris),
            "antal": int(antal),
            "sald": int(sald),
            "kvar": int(antal) - int(sald)
        }

        if kategori in self.kategorier:
            self.kategorier[kategori].append(produkt)
        else:
            print(f"⚠️ Okänd kategori: {kategori}")

    def hamta_inventarier(self):
        """Returnerar en dictionary för hela lagret."""
        return self.kategorier

    def berakna_total_varde(self):
        """Beräknar den totala värdet för allt i lager."""
        total = 0
        for cat, produkter in self.kategorier.items():
            for p in produkter:
                total += p["kvar"] * p["pris"]
        return total
