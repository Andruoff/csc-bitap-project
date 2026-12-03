import bitap

pfile = "pokemon.txt"
DIFFERENCE_MARGIN = 4
matches = []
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

def main():

    # num = 1<<5
    # bitap.printb(num)
    
    input = "Example"
    matching = "Hi Im taking an example and people do this thing "

    superstring = txttostring(pfile)

    #bitap.bitap("abdabababc", "ababc", DIFFERENCE_MARGIN)
    #matches = bitap.bitap(matching, input, DIFFERENCE_MARGIN)
    matches = bitap.bitap(superstring, "calyrex", DIFFERENCE_MARGIN)

    # print out nice stuff here
    # go backwards until hyphen
    # new string to go forwards until end or hyphen
    # capitalize and return this
    for key in matches:
        print(superstring[key])

    # print(matches)



if __name__ == '__main__':
    main()