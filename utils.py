def getText(message):
   while True:
    value = input(message)
    if len(value) == 0:
        print("This data is empty")
        continue
    return value

def getInt(message):
    while True:
      try:
        value = int(input(message))
      except ValueError as e:
        print(e,"please int data enter")
        continue
      if value < 0:
            print("data must be positive")
            continue
      return value

def getAge(message):
    while True:
      try:
        value  = int(input(message))
      except ValueError as e:
        print(e,"please int data enter")
        continue
      if value < 0:
           print("age must be positive")
           continue
      return value

def getBloodGroup(message):
    while True:
      try:
        value = int(input(message))
      except ValueError as e:
        print(e,"please int data enter")
        continue
      if value < 1 or value > 4:
            print("Blood Group must be 1-4")
            continue
      return value