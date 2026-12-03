from dataclasses import dataclass,replace 

@dataclass(frozen=True)
class Customer:
    name:str
    tags:list[str]


#Step 1 create Original Object 
customer = Customer(
    name="John",
    tags=["payment","refund"]
)

#Step 2 Create new Object using replace 

new_customer = replace(
    customer,
    name="David"
)

#Step 3 Compare objects and their nested lists 

print(f"Orignial Custer:",customer)
print(f"New Customer:",new_customer)

print("Same Customer Object:", customer is new_customer)
print("Same tag list:",customer.tags is new_customer.tags)

#Step 4 Modify tag list 
new_customer.tags.append('failed')
# Step 5: Inspect both objects again.
print("\nAfter modifying new_customer.tags:")

print("Original customer:", customer)
print("New customer:", new_customer)
