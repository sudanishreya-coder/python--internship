imp=int(input("Impressions: "))
click=int(input("Click: "))
spend=float(input("Spend: "))
leads=int(input("Leads: "))

ctr=(click/imp)*100
ptr=spend/click
stp=spend/leads

print(f"CTR: {ctr:2f}% ptr: {ptr:.2f}% stp: {stp:>2f}")