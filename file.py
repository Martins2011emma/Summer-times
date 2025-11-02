def check_hot_weather_attire(temperature, humidity, is_sunny=False):
    """
    Checks if the weather is suitable for wearing hot weather clothes.

    Args:
        temperature (float): The temperature in degrees Celsius.
        humidity (float): The humidity percentage (0-100).
        is_sunny (bool): Whether it is currently sunny.

    Returns:
        str: A recommendation string.
    """
    # Define thresholds (these can be adjusted based on personal preference)
    TEMP_THRESHOLD_HOT = 25  # Celsius
    HUMIDITY_THRESHOLD_HIGH = 60 # Percentage

    # Base recommendation for hot weather
    recommendation = "The weather is suitable for wearing hot weather clothes (e.g., shorts, t-shirt, light fabrics like linen or cotton)."

    if temperature < TEMP_THRESHOLD_HOT:
        recommendation = "The temperature is a bit low for strictly hot weather clothes. You might want a light layer, like a t-shirt and jeans."
    
    if humidity > HUMIDITY_THRESHOLD_HIGH:
        recommendation += " The humidity is high, so opt for loose-fitting, breathable fabrics to allow for airflow."
    
    if is_sunny:
        recommendation += " It is sunny, so consider a hat and sunglasses."
    
    if temperature >= TEMP_THRESHOLD_HOT and humidity <= HUMIDITY_THRESHOLD_HIGH:
        recommendation += " Enjoy the perfect hot weather!"

    return recommendation

# --- How to use the program (User Input) ---

if __name__ == "__main__":
    try:
        current_temp = float(input("Enter the current temperature in Celsius: "))
        current_humidity = float(input("Enter the current humidity percentage (e.g., 50 for 50%): "))
        is_sunny_input = input("Is it sunny? (yes/no): ").lower()
        is_sunny_bool = is_sunny_input == 'yes'

        result = check_hot_weather_attire(current_temp, current_humidity, is_sunny_bool)
        print("\n--- Clothing Recommendation ---")
        print(result)
        print("-------------------------------")

    except ValueError:
        print("Invalid input. Please enter numerical values for temperature and humidity.")

