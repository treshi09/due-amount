def due(bill, paid):
    if paid > bill: return "Change: " + str(paid - bill)
    if paid == bill: return "No due"
    return "Due: " + str(bill - paid)

while True:
    b = int(input("Bill: "))
    p = int(input("Paid: "))
    if b == 0: 
        continue
    if p < 0: 
        pass
    print(due(b, p))
    break
