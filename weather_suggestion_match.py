#the program will ask the user about the current weather and suggest what they should do.
print("Welcome to the Weather Suggestion App!")
print("\nSelect the current weather condition from the following options:")
print("1. Sunny")
print("2. Rainy")
print("3. Cloudy")
print("4. Snowy")
print("5. Windy")
weather= input("\nEnter your choice:").lower()
match weather:
    case"sunny":
        print("It's a sunny day!")
        print("Suggestion: Wear sunglasses and apply sunscreen. Enjoy outdoor activities!")
    case"rainy":
        print("It's a rainy day!")
        print("Suggestion: Carry an umbrella and wear a raincoat. Stay dry and safe!")
    case"cloudy":
        print("It's a cloudy day!")
        print("Suggestion: Bring a light jacket and be prepared for possible rain.")
    case"snowy":
        print("It's a snowy day!")
        print("Suggestion: Dress warmly and be cautious of slippery surfaces.")
    case"windy":
        print("It's a windy day!")
        print("Suggestion: Wear layers and secure loose items to prevent them from being blown away.")  
    case _:
        print("Invalid choice. Please select a valid weather condition from the options provided.") 
        