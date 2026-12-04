name = input("what's your Name?")

match name:
    case "Harry" | "Hermoine"  | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("who?")