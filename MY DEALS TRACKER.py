
import datetime
import os
import time
import re

def color_text(text, color_code):
    return f"\033[{color_code}m{text}\033[0m"

def record_transaction():
    # Colors: 95 is Pink
    CYAN, GREEN, YELLOW, RED, WHITE, PINK = "36", "32", "33", "31", "37", "95"
    os.system('') 

    folder_path = "C:\\My_Deals"
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    file_path = os.path.join(folder_path, "MY_DEALS.txt")

    print(color_text("\n===============================", CYAN))
    print(color_text("          MY DEALS: SHREE", YELLOW))
    print(color_text("===============================", CYAN))
    
    # 1. Product Name
    print(color_text("-------------------------------", RED))
    product = input(color_text("1. PRODUCT Name: ", GREEN))
    
    # 2. Currency Selection
    print(color_text("-------------------------------", RED))
    print(color_text("Choose Currency:", YELLOW))
    print("1. INR (₹)")
    print("2. USD ($)")
    curr_choice = input(color_text("Enter choice (1 or 2): ", GREEN))
    
    if curr_choice == "2":
        symbol = "$"
    else:
        symbol = "₹"

    # 3. Automated Math Section
    print(color_text("-------------------------------", RED))
    try:
        # Restore the "x" feature: Allow inputs like "5x" or "10X"
        qty_raw = input(color_text("2. QUANTITY of PRODUCT: ", GREEN))
        
        # Extract numbers only for calculation using Regex
        # This keeps the 'x' for display but uses the number for math
        qty_numeric_match = re.search(r"[-+]?\d*\.?\d+", qty_raw)
        if qty_numeric_match:
            quantity_val = float(qty_numeric_match.group())
        else:
            raise ValueError("No number found in quantity")
        
        price_input = input(color_text(f"3. PRICE PER PRODUCT ({symbol}): ", GREEN))
        # Handle case where user might type symbol in price
        price_numeric_match = re.search(r"[-+]?\d*\.?\d+", price_input)
        if price_numeric_match:
            price_per_unit = float(price_numeric_match.group())
        else:
            raise ValueError("No number found in price")
        
        # AUTOMATIC CALCULATION
        total_calculated = quantity_val * price_per_unit
        total_str = f"{symbol}{total_calculated:,.2f}"
        
        # 4. CONFIRMATION SCREEN (Using PINK)
        print(color_text("\n--- REVIEW YOUR DEAL ---", PINK))
        print(f"Product: {product}" )
        print(f"Quantity: {qty_raw}") # Shows original input like "5x"
        print(f"Price: {symbol}{price_per_unit:,.2f}")
        print(color_text(f"TOTAL CALCULATED: {total_str}", CYAN))
        print(color_text("-------------------------------", YELLOW))
        
        confirm = input(color_text("PRESS ENTER TO CONFIRM & SAVE (or type 'n' to cancel): ", WHITE))
        
        if confirm.lower() == 'n':
            print(color_text("\n❌ Deal Cancelled.", RED))
        else:
            now = datetime.datetime.now()
            auto_date = now.strftime("%d-%m-%Y %H:%M")

            entry = (
                f"DATE:    {auto_date}\n"
                f"PRODUCT: {product}\n"
                f"QUANTITY:{qty_raw}\n"
                f"PRICE:   {symbol}{price_per_unit:,.2f}\n"
                f"TOTAL:   {total_str}\n"
                f"{'-' * 30}\n"
            )

            with open(file_path, "a", encoding="utf-8") as file:
                file.write(entry)
            
            print(color_text(f"\n✅ SUCCESS! {total_str} SAVED.", GREEN))
            os.startfile(folder_path)

    except ValueError:
        print(color_text("\n❌ ERROR: Enter valid numbers for Quantity/Price!", RED))
    except Exception as e:
        print(color_text(f"\n❌ ERROR: {e}", RED))

    print(color_text("\nPress ENTER to close...", YELLOW))
    input()

if __name__ == '__main__':
    record_transaction()
