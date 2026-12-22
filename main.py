transactions=[
    {
        "id":1,
        "title":"salary",
        "amount":50000,
        "type":"income",
        "category":"job",
        "date":2026
    },
    {
        "id":2,
        "title":"groceries",
        "amount":3000,
        "type":"expense",
        "category":"food",
        "date":2026
    },
    {
        "id":3,
        "title":"electricity",
        "amount":2000,
        "type":"expense",
        "category":"bills",
        "date":2026
    },
    {
        
        "id":4,
        "title":"freelancing",
        "amount":8000,
        "type":"income",
        "category":"work",
        "date":2026
    },
    {
        "id":5,
        "title":"transport",
        "amount":1500,
        "type":"expense",
        "category":"travel",
        "date":2026
    }
]
money=0
for r in transactions:
    if r["type"]=="income":
        money+=r["amount"]
        
print("total income is :",money)

total_expense=0
for r in transactions:
    if r["type"]=="expense":
        total_expense+=r["amount"]
        
print("total expense is:",total_expense)

remaining_balence=money-total_expense
print("remaining balence is :",remaining_balence)

user1=input("enter title of your transactions:")
user2=int(input("enter total amount  in numbers:"))
user3=input("enter type of your transaction:")
while user3.lower() not in ["income","expense"]:
    user3=input("enter income or expense:")
user4=input("enter category of your transaction:")
user5=int(input("enter date of your transaction:"))
print(len(transactions))
new_transactions={
        "id":len(transactions)+1,
        "title":user1,
        "amount":user2,
        "type":user3,
        "category":user4,
        "date":user5
}
transactions.append(new_transactions)
for r in transactions:
    print(r)
#history
user7=input("enter transactions title to search:")
found=False
for r in transactions:
    if r["title"].lower()==user7.lower():
        print("transacton found")
        print(r)
        found=True
if found==False:
        print("no matching transaction found")


ask8=input("enter category:")
category_total=0
found=False
for r in transactions:
    if r["type"]=="expense" and r["category"].lower()==ask8.lower():
        category_total+=r["amount"]
        found=True
if found:
    print("sooo total amount for ths transactons is:",category_total)
else:
    print("no matching data found")