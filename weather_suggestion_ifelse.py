print("Welcome to weather suggestion app")
weather=input("Enter today's weather:").lower()
if weather=="sunny":
    print("It's a sunny day!")
    print("Suggestion: Wear sunglasses and apply sunscreen. Enjoy outdoor activities!")
elif weather=="rainy":
    print("It's a rainy day!")
    print("Suggestion: Carry an umbrella and wear a raincoat. Stay dry and safe!")
elif weather=="cloudy":
    print("It's a cloudy day!")
    print("Suggestion: Bring a light jacket and be prepared for possible rain.")
elif weather=="snowy":
    print("It's a snowy day!")
    print("Suggestion: Dress warmly and be cautious of slippery surfaces.")
elif weather=="windy":
    print("It's a windy day!")
    print("Suggestion: Wear layers and secure loose items to prevent them from being blown away.")
else:
    print("Invalid choice. Please select a valid weather condition from the options provided.")