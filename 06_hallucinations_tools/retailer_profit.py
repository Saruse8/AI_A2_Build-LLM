"""Ověření příkladu s maloobchodníkem (krok 6c) – přesná aritmetika v kódu."""
from decimal import Decimal as D, ROUND_HALF_UP
import math

bought = 1247
cost, price, disc = D("38.75"), D("64.90"), D("0.12")

sold = math.floor(bought * D("0.83"))        # 83 %, zaokrouhleno dolů
returned = math.floor(sold * D("0.07"))      # 7 % prodaných, zaokrouhleno dolů
unsold = bought - sold                        # vrácené kusy se znovu neprodávají
net_price = price * (1 - disc)                # cena po 12% slevě

revenue = sold * net_price
refunds = returned * net_price                # plná refundace = to, co zákazník zaplatil
unsold_rev = unsold * D("21.40")
purchase = bought * cost
shipping = bought * D("2.85")
fixed = D("6730")

profit = revenue - refunds + unsold_rev - purchase - shipping - fixed
for name, val in [("sold", sold), ("returned", returned), ("unsold", unsold),
                  ("net price", net_price), ("revenue", revenue), ("refunds", refunds),
                  ("unsold revenue", unsold_rev), ("purchase", purchase),
                  ("shipping", shipping), ("fixed", fixed)]:
    print(f"{name:15} {val}")
print("FINAL PROFIT:", profit.quantize(D("0.01"), ROUND_HALF_UP))
