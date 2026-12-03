import bitap
import sys

pfile = "pokemon.txt"
DIFFERENCE_MARGIN = 3
# put anything close here


# take a text document
# read it all, remove any dashes, spaces, and periods
# replace newline characters with dashes
# decapitalize all of it
# return as a string
def txttostring(path) -> str:
    
    with open(path, 'r') as file:
        file_content = file.read()
        file_content = file_content.replace(" ", "").replace(".", "").replace("-", "")
        file_content = file_content.replace("\n", "-")
        file_content = file_content.lower()
        
        return file_content

def iterative_bitap(string: str, substring: str):

    margin = len(substring) - DIFFERENCE_MARGIN
    current_allowed_error = 0

    match = None
    while current_allowed_error <= margin:
        print("Attempting at allowed error: " + str(current_allowed_error))
        match = bitap.bitap(string, substring, current_allowed_error)
        if match:
            return match
        else:
            current_allowed_error += 1

    return None

def main():

    # num = 1<<5
    # bitap.printb(num)
    

    superstring = txttostring(pfile)

    while True:
        loop(superstring)

def loop(superstring):

    print("Enter your first name below!")
    name = input()
    match(name):
        case "quit" | "q" | "Quit" | "quit" | "n" | "N" | "No" | "Q" | "no":
            quit()
        case _:
            pass

    print(name + ", huh. That's a weird one.")
    print("Let's see which 'mon your name is closest to.")


    match = iterative_bitap(superstring, name)

    if match == None:
        print("Aw bummer! Your name isn't close enough to any pokemon.")
        return

    def search(position: int):
        viewer = position
        stopping = ""
        while stopping != "-":
            viewer -= 1
            stopping = superstring[viewer]

        start = viewer + 1
        length_counter = 0
        stopper = ""

        sim = ""

        while True: 
            #print(stopper)
            if stopper != "-" and start + length_counter <= len(superstring) - 2:
                stopper = superstring[start + length_counter]
                length_counter += 1
            else:
                for i in range(start, start + length_counter - 1):
                    sim += superstring[i]
                break
        

        sim = sim.capitalize()
        return sim

    match = search(match)
    # print out nice stuff here
    # go backwards until hyphen
    # new string to go forwards until end or hyphen
    # capitalize and return this
    

    print("Wow! Our marvelous machine has determined that your name is closest to " + str(match) + ", " + name + "!")
    return


if __name__ == '__main__':
    main()