#ohms Law Calculator
while True;
  try:
      voltage = float(input("Enter voltage (V): "))
      resistance = float(input("Enter Resistance(Ohms): "))
      if resistance == 0:   
          print("Error: Resistance cannot be zero")
          continue         
      current = voltage/resistance
      power = voltage*current
      print("Current (A):", current)
      print("Power (W):", Power)
      choice = input("Do you want another calculation? (Yes/no: ")
      if choice.lower() != "yes":
         break
except ValueError:
      print("Error: Please enter numerical values only")

