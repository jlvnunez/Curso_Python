from classes028 import *

def main():
  t= Termostato()
  try:
     t.temperatura = 22
  except Exception as e:
    print(f"houve um problema:{e}")   

  print(f"A Temperatura atual é de [bold green on green]{t.ftempertura}[/]")   

if __name__ == "__main__":
  main()

   