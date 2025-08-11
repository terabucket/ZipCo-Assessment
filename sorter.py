def sort(width, height, length, mass):
  if width <= 0 or height <= 0 or length <= 0 or mass < 0:
    raise ValueError("Dimensions and mass must be positive")
  # Calculate volume
  volume = width * height * length
  
  # Determine if the package is bulky
  is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
  
  # Determine if the package is heavy
  is_heavy = mass >= 20
  
  # Dispatch logic
  if is_bulky and is_heavy:
    return "REJECTED"
  elif is_bulky or is_heavy:
    return "SPECIAL"
  else:
    return "STANDARD"

# Example usage:
print(sort(160, 100, 100, 10))  # Output: SPECIAL
print(sort(50, 40, 30, 25))     # Output: SPECIAL
print(sort(200, 200, 200, 25))  # Output: REJECTED
print(sort(50, 40, 30, 10))     # Output: STANDARD