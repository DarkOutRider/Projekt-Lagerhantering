import csv
import os
import locale


'''
FILNAMN.PY: Lagerhantering om godis

__author__  = "Ludvig Hellström"
__version__ = "1.0.0"
__email__   = "Ludvig.Hellstrom@elev.ga.ntig.se"
'''




products = []           #lista

def format_currency(value):
    return locale.currency(value,grouping=True)



"""def list_products(products):
    for idx, product in enumerate(products, 0):
        print(f"{idx}) {product["name"]} ")"""


def view_inventory(products):
    # skapa sidhuvudet av tabellen:
    header = f"{'#':<6} {'NAMN':<24} {'BESKRIVNING':<50} {'PRIS':<14} {'KVANTITET':<10}" #Det här är meningar/titlar och nummrerna är mellanrummet mellan orden
    separator = "-" * 108           #linje

    # rader för varje produkt:
    rows = []

    for index, product in enumerate(products, 1):
        name = product['name']
        desc = product['desc']
        price = product['price']
        quantity = product['quantity']
    
        price = locale.currency(price, grouping=True)
        row = f"{index:<5} {name:<25} {desc:<50} {price:<14} {quantity:<10}"

        rows.append(row)



    # kombinera sidhuvud och rader:
    inventory_table = "\n".join([header, separator] + rows)

    return f"{inventory_table}"


def view_products(idx, products):
    product = products[idx]
    print(f"ID #: {product["id"]} \nNamn: {product["name"]} \n Desc: {product["desc"]} \n price: {product["price"]} kr \n quantity: {product["quantity"]}")

def add_product(products):

    find_max = max(products, key=lambda id: id["id"])
    max_id = find_max["id"]
    print(f"Kommer ha ID {max_id + 1}")

    new_id = max_id + 1

    name = input("namn på product: ")
    desc = input("desc på product: ")
    price = float(input("pris på product: "))
    quantity = int(input("kvantitet: "))


    product = products.append(
        {
            "id": new_id,       
            "name": name,
            "desc": desc,
            "price": price,
            "quantity": quantity 
        }
    )
    return product



def load_data(filename): 
    with open(filename, 'r', encoding="utf-8") as file:       #öppnar en fil med read-rättighet
        reader = csv.DictReader(file)
        for row in reader:
            id = int(row['id'])
            name = row['name']
            desc = row['desc']
            price = float(row['price'])
            quantity = int(row['quantity'])

            
            
            products.append(
                {                   
                    "id": id,       
                    "name": name,
                    "desc": desc, 
                    "price": price,
                    "quantity": quantity
                }
            )


locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

load_data('products.csv')
os.system("cls")
import msvcrt

def select_product(products):
    index = 0

    while True:
        os.system("cls")
        print("Använd upp och ned pilerna och tryck ENTER för att väla produkten:\n")

        # Här läggs listan till där man kan välja
        for i, product in enumerate(products):
            marker = ">" if i == index else " " #Den här visar m arkeraren så att man vet vad man väljer
            print(f"{marker} {i+1}. {product['name']}")

        key = msvcrt.getch()

        # använder upp pilen
        if key == b'H':  
            index = (index - 1) % len(products)

        # använder ner pilen
        elif key == b'P':  
            index = (index + 1) % len(products)

        # enter för att välja
        elif key == b'\r':
            return index

while True:

    print("------------------------------------------------------------------------------------------------------------")
    print("Godis lagret                                                 V = visa, L = lägg till, R = ta bort, C = ändra")
    print("------------------------------------------------------------------------------------------------------------")
    print(view_inventory(products))
    option = (input("vad vill du göra? "))
    
    

    if option == "v" and "V":
        idx = select_product(products)
        os.system("cls")
        view_products(idx, products)
        

    elif option == "l" and "L":
        product = add_product(products)
        # print(f"Lade till: {product["name"]}")
        print("produkten har lagts till")

    elif option == "r" and "R":
        idx = int(input("välj vilken product med id nummer: "))
        products.pop(idx - 1)

    elif option == "c" and "C":
        option = input("välj vilken product med id nummer:")
        idx = int(option)
        placeholder = products[idx]
        print("du vill ändra produkt: ", placeholder["name"])

        name = input("Nytt namn: ")
        desc = input("Ny beskrivning: ")
        price = input("Nytt pris: ")
        quantity = float(input("Ny antal: "))

        placeholder["name"] = name
        placeholder["desc"] = desc
        placeholder["price"] = price
        placeholder["quantity"] = quantity
    input()


    import csv



    # This define the CSV file path
    csv_file_path = "products.csv"

    # Write the products data to a CSV file
    with open(csv_file_path, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["id", "name", "desc", "price", "quantity"])
        writer.writeheader()  # Write the header row
        writer.writerows(products)  # Write the product data

    print(f"Data successfully saved to {csv_file_path}")