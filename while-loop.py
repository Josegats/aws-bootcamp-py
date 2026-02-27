print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

import random
#va generar un numero aleatorio entre 1 y 10 mediante el uso de la funcion radint() del modulo
number = random.randint(1,10)
#creamos un valor booleano a la variable isguessright
isGuessRight = False
#el bucle de while se repetira el codigo dentro del bucle hasta que se adivine el numero correcto
#lo que esta representado por la condicion isguessright!=true
while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ") 
    if int(guess) == number:
        print("You guessed {}. That is correct! You win!".format(guess))
        isGuessRight = True
    else:
        print("You guessed {}. Sorry, that isn’t it. Try again.".format(guess))