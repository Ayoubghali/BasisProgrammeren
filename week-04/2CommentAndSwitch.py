# Hier zeg je wat getal1  is en zet je bij ("") zet je tekst wat hun gaan zien & int betekend zodat hun het kunnen invullen
getal1 = int(input("Geef een getal op:"))
getal2 = int(input("Geef een getal op:"))


# Hier geef je hun een keuze die ze kunnen maken
keuze = str(input("Wil je + of - of x of %: "))

# Hier wordt gekeken welk symbool is opgegeven en bij getal1 + getal en (+) staat voor wat het is plus of min etc
match keuze:
    case "+":
        print("De uitkomst bij optellen is:" , (getal1 + getal2))
    
    case "-":
        print("De uitkomst bij min is:" , (getal1 - getal2))

    case "x":
        print("De uitkomst bij keer is:" , (getal1 * getal2))

    case "%":
        print("De uitkomst bij delen is:" , (getal1 / getal2))
    