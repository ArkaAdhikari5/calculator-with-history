History_file = "history.txt"
def show_history():
  file = open(History_file, 'r')
  lines = file.readlines()
  if len(lines) == 0:
    print('No history find')
  else:
    for line in reversed(lines):
      print(line.strip())
  file.close()

def clearhistory():
  file = open(History_file, 'w')
  file.close()
  print('History cleared.')

def save_to_history(equation, result):
  file = open(History_file,'a')
  file.write(equation + "=" + str(result)+ "\n")
  file.close()

def calculate(user_input):
  parts = user_input.split()
  if len(parts) != 3:
    print('invalid input. use format: number operation number (eg 8 + 8)')
    return
  
  num1 = float(parts[0])
  op = parts[1]
  num2 = float(parts[2])
  if op == "+":
    result = num1 + num2
  elif op == "-":
    result = num1 - num2
  elif op == "*":
    result = num1 * num2
  elif op == "/":
    if num2 == 0:
      print("cannot divide by zero")
      return
    result = num1 /num2
  else:
    print('invalid operator use only + - * /')
    return
  if int(result) == result:
    result = int(result)
    print("Result",result)
    save_to_history(user_input, result)
  
def main():
    print('---SIMPLE CALCULATOR (type history, clear, exit)')
    while True:
      user_input = input("Enter calculation (+ - * /) or command(history clear or exit): ")
      if user_input == "exit":
        print('Goodbye')
        break
      elif user_input == 'history':
        show_history()
      elif user_input == 'clear':
        clearhistory()
      else:
        calculate(user_input)

main()



    

   
  

  


