"""
Virtual Coffee Shop Simulator
A random script that generates quirky coffee orders
"""
import random
import time

# Coffee ingredients
SIZES = ["Tiny", "Small", "Medium", "Large", "Bucket-sized", "Mega", "Venti", "Trenta"]
TYPES = ["espresso", "latte", "cappuccino", "mocha", "americano", "macchiato", 
         "flat white", "cortado", "affogato", "cold brew", "nitro cold brew", 
         "frappuccino", "turkish coffee", "irish coffee", "vietnamese coffee"]
MILKS = ["oat", "almond", "soy", "regular", "coconut", "cashew", "hemp", "rice", "lactose-free"]
EXTRAS = ["extra foam", "no foam", "double shot", "triple shot", "quad shot", "caramel drizzle", 
          "chocolate sprinkles", "cinnamon", "vanilla syrup", "hazelnut syrup", "pumpkin spice",
          "whipped cream", "extra whipped cream", "chocolate sauce", "caramel sauce",
          "honey", "agave", "brown sugar", "sea salt", "lavender", "cardamom"]
TEMPERATURES = ["iced", "hot", "extra hot", "lukewarm", "room temperature"]
CUSTOMER_MOODS = ["cheerful", "grumpy", "confused", "in a hurry", "extremely specific"]

def generate_order():
    """Generate a random coffee order"""
    size = random.choice(SIZES)
    temp = random.choice(TEMPERATURES)
    milk = random.choice(MILKS)
    coffee = random.choice(TYPES)
    extra = random.choice(EXTRAS)
    mood = random.choice(CUSTOMER_MOODS)
    
    return f"{size} {temp} {milk} {coffee} with {extra}", mood

def run_shop():
    """Run the virtual coffee shop"""
    print("☕ Welcome to Random Bytes Coffee Shop! ☕")
    print("=" * 50)
    print()
    
    order_count = 0
    
    while order_count < 10:
        input("Press Enter for next customer... ")
        order_count += 1
        
        order, mood = generate_order()
        
        print(f"\n🚶 Customer #{order_count} walks in ({mood})...")
        time.sleep(0.5)
        print(f'💬 "I\'ll have a {order}, please!"')
        print()
        
    print("=" * 50)
    print("🎉 Coffee rush is over! Great job, barista! 🎉")

if __name__ == "__main__":
    run_shop()
