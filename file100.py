def shutdown():
  """
  Prompts the user for a shutdown decision and displays a message based on their input.
  """
  user_input = input("Do you want to shut down? (yes/no): ") # Get input from the user [3]

  if user_input == "yes":
    print("shutting down") # Condition 1: User enters 'yes'
  elif user_input == "no":
    print("about shut down") # Condition 2: User enters 'no'
  else:
    print("sorry") # Condition 3: Any other input

# Call the function to start the process
shutdown()