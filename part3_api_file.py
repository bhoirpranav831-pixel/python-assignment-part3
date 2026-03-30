## =======TASK-1 = FILE READ AND WRITE BASICS=========

## PART = A  WRITE

## CREAT PYTHON TXT FILE 

filename = "python_notes.txt" 

## WRITE MOD AND ENCODING
try:
    with open(filename, "w", encoding="utf-8") as file:
    
        file.write("Topic 1: Variables store data.\n")
        file.write("Topic 2: Lists are ordered.\n")
        file.write("Topic 3: Dictionaries store key-value pairs.\n")

    file.close()
    print("File written successfully")

except:
    print("something went wrong while writing")


## APPEND MODE AND ADDING TWO MORE LINE IN TXT FILE 
try:
    file = open(filename, "a")

    extra1 = "Topic 4: Loops repeat things.\n"
    extra2 = "Topic 5: Functions are useful.\n"

    file.write(extra1)
    file.write(extra2)

    file.close()
    print("More data added")

except:
    print("Error while appending data")


## PART = B - READ

## READ FILE BACK AND PRINT IN NUMBERED AND STRIPIING NEWLINE CHARACTER (\N)
try:
    file = open(filename, "r")

    allLines = file.readlines()
    file.close()

    print("File content:\n")

    count = 0

    for line in allLines:
        cleaned = line.strip()
        print(count, "-", cleaned)
        count += 1

## TOTAL NUMBER OF LINE IN FILE 
    total = len(allLines)
    print("Total lines are:", total)

## ask user for search word
    word = input("Enter word to search: ")
    word = word.lower()

    found = False 

    for line in allLines:
        if word in line.lower():
            print("Found:", line.strip())
            found = True

    if found == False:
        print("No matches found")
except:
    print("Error while reading file")




##===========TASK-2 = API INTEGRATION===========

import requests

baseurl = "https://dummyjson.com/products"

## FETCH AND DISPLAY PRODUCT

try:
    res = requests.get(baseurl + "?limit=20")
    jsonData = res.json()

    productList = jsonData["products"]

    print("\n--- Product List (20 Items) ---")
    print("ID  | Title                          | Category      | Price    | Rating")
    print("----|--------------------------------|---------------|----------|-------")

    for item in productList:
        shortTitle = item['title'][:30]
        print(f"{item['id']:<3} | {shortTitle:<30} | {item['category']:<13} | ${item['price']:<8} | {item['rating']}")

except Exception as error:
    print("Something went wrong while fetching:", error)


## FILTER SORT

try:
    highRated = []

    for p in productList:
        if p["rating"] >= 4.5:
            highRated.append(p)
    sortedList = sorted(highRated, key=lambda x: x["price"], reverse=True)
    print("--- Filtered Products (Rating >= 4.5, Sorted by Price Desc) ---")
    for product in sortedList:
        print(f"{product['title']} | Price: ${product['price']} | Rating: {product['rating']}")

except requests.exceptions.ConnectionError:
    print("Connection failed Please check your internet.")
except requests.exceptions.Timeout:
    print("Request timed out Try again later.")
except Exception as error:
    print("Error:", error)


## SEARCG BY CATEGORY

try:
    
    laptopRes = requests.get(baseurl + "/category/laptops")
    laptopData = laptopRes.json()

    laptopsList = laptopData["products"]

    print("\n--- Laptop Products ---")

    for lap in laptopsList:
        name = lap["title"]
        price = lap["price"]

        print(name + " - $" + str(price))   # mixing string concat instead of f-string

except Exception as e:
    print("Laptop fetch failed:", e)


## POST REQUEST (SIMULATED)
try:
    myProduct = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }

    postRes = requests.post(baseurl + "/add", json=myProduct)

    print("--- POST Response ---")

    result = postRes.json()
    print(result)  

except Exception as e:
    print("POST request error:", e)



    ##==========TASK-3 = EXCEPTION HANDLING============

import requests

## PART-A = GUARDED CALCULATOR

def safeDivide(x, y): 
    try:
        result = x / y
        return result
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

## TESTING OF PART A
print("\n--- Part A: Safe Divide ---")
print(safeDivide(10, 2))     
print(safeDivide(10, 0))     
print(safeDivide("ten", 2))  


## PART-B = GUARDED FILE READER 

def readFileSafely(fileName):
    try:
        f = open(fileName, "r", encoding="utf-8")
        data = f.read()
        f.close()
        return data
    except FileNotFoundError:
        print("File not found ->", fileName)
    finally:
        print("Tried reading file...")

## TESTING OF PART B
print("\n--- Part B: File Reader ---")
print(readFileSafely("python_notes.txt"))   
print(readFileSafely("ghost_file.txt"))     


## PART-C = REBUST API CALLS 
base_url = "https://dummyjson.com/products"

print("--- Part C: API Calls ---")

## REQUEST OF 20 PRUDUCT

try:
    res = requests.get(base_url + "?limit=20", timeout=5)
    data = res.json()
    print("Fetched products successfully.")
except requests.exceptions.ConnectionError:
    print("Connection failed. Check internet maybe?")
except requests.exceptions.Timeout:
    print("Request took too long...")
except Exception as err:
    print("Some other error:", err)


## GET LAPTOP CATEGORY

try:
    res = requests.get(base_url + "/category/laptops", timeout=5)
    laptopData = res.json()
    print("Fetched laptops successfully.")
except requests.exceptions.ConnectionError:
    print("Connection failed. Check internet maybe?")
except requests.exceptions.Timeout:
    print("Request took too long...")
except Exception as e:
    print("Error:", e)


# POST request
try:
    newProd = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }

    res = requests.post(base_url + "/add", json=newProd, timeout=5)

    respData = res.json()
    print("POST worked:", respData)

except requests.exceptions.ConnectionError:
    print("Connection failed. Check internet maybe?")
except requests.exceptions.Timeout:
    print("Request took too long...")
except Exception as e:
    print("Error:", e)



## PART-D = INPUT VALIDATION LOOP

## ASK THE USER FOR PRODUT BY PRODUCT ID
print("\n--- Part D: Product Lookup ---")

while True:
    userInput = input("Enter product ID (1–100) or 'quit': ")

    if userInput.lower() == "quit":
        print("Okay, exiting...")
        break
    if not userInput.isdigit():
        print("Please enter a valid number.")
        continue

    prodId = int(userInput)

## INPUT INTEGER WARNING 
    if prodId < 1 or prodId > 100:
        print("ID should be between 1 and 100.")
        continue
## GET REQUEST TO DUMMY JSON URL 
    try:
        res = requests.get(base_url + "/" + str(prodId), timeout=5)

## CHECKING OF PRODUCT 
        status = res.status_code  
        if status == 404:
            print("Product not found.")
        elif status == 200:
            prod = res.json()
            title = prod["title"]
            price = prod["price"]
            print("Title:", title, "| Price: $" + str(price))
        else:
            print("Got unexpected status:", status)
    except requests.exceptions.ConnectionError:
        print("No internet connection.")
    except requests.exceptions.Timeout:
        print("Server is slow, try again.")
    except Exception as e:
        print("Error occurred:", e)





##============PART-4 = LOGGING TO FILE===============

import requests
from datetime import datetime

## CREAT TXT LOG FILE 

logFile = "error_log.txt"

## FOR THE DATE AND TIME 
def writeLog(src, errType, msg):
    timeNow = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    line = f"[{timeNow}] ERROR in {src}: {errType} - {msg}\n"

    f = open(logFile, "a", encoding="utf-8")
    f.write(line)
    f.close()


## TRIGER CONNETION ERROR

try:
    res = requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
except requests.exceptions.ConnectionError as e:
    print("Connection error triggered.")
    errorMsg = str(e)
    writeLog("fetch_products", "ConnectionError", errorMsg)


## TRIGGER HTTP 404 ERROR
#  
try:
    res = requests.get("https://dummyjson.com/products/999", timeout=5)

    status = res.status_code  
    if status != 200:
        print("HTTP error triggered (probably 404).")

        msg = str(status) + " Not Found for product ID 999"

        writeLog(
            "lookup_product",
            "HTTPError",
            msg
        )

except requests.exceptions.ConnectionError:
    print("Connection failed.")
except requests.exceptions.Timeout:
    print("Request timed out.")
except Exception as e:
    print("Unexpected error:", e)

## READ AND DISPLAY LOG FILE
print("--- Error Log Contents ---")
try:
    f = open(logFile, "r", encoding="utf-8")

    data = f.read()
    f.close()

    print(data)
except FileNotFoundError:
    print("No log file found yet.")
