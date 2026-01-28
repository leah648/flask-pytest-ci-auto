def is_positive(number):
  return number > 0

def is_in_range(number, min_value, max_value):
  return min_value <= number <= max_value

def is_integer(value):
  return isinstance(value, int)