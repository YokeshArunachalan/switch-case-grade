grade = str(input("Enter Your Grade : "))

match grade:
   
  case "A":
    print("Excellent")
  case "B":
    print("Good Job")
  case "C":
    print("Passed")
  case "D":
    print("You Failed")
  case "O":
    print("Outstanding")
  case _:
    print("Invalid Grade")