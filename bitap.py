EXTRA_SPACE = 0

def printb(input):
    print(f"{input:b}")

def reverse(string):
    return string[::-1]


def bitap(string: str, substring: str, margin: int) -> list:

    findings = {}

    ## first clean the substring
    substring = substring.lower()

    ## << is left bit shift
    ## | is OR

    ## first get some masks for each character in substring
    number = 1

    ## Outputs a long binary number, with a leading 1, then expands outwards
    def maskmaker(target: chr, mask_string: str, polarity: int) -> int:
        mask = 1

        # polarity determines if it places a 1 into 0s where it is the same, or 0s into 1s
        if polarity == 1:
            for char in mask_string:
                if char == target:
                    mask = (mask << 1) + 1
                else:
                    mask = (mask << 1)

            # what is this here for
            # BUG
            # mask >> 1 


        # it places a 0 into 1s instead
        else:
            for char in mask_string:
                if char == target:
                    mask = (mask << 1)
                else:
                    mask = (mask << 1) + 1

        return mask

    masks = {}
    small_masks = {}

    ## in the search term
    ## make a mask for each character it has
    ## add them to a dictionary
    # BUG potential: duplicate letters

    for char in substring:
        # # masks the string
        # new_mask = maskmaker(char, string, 1)
        # masks[char] = new_mask

        # masks for the substring
        new_mask = maskmaker(char, reverse(substring), 0)
        # print(char)
        # printb(new_mask)
        # printb((1 << (len(substring))) - 1)

        newer_mask = 0

        ## BUG tape is being fed in the wrong way

        for char in str():
            pass


        new_mask = new_mask & (1 << (len(substring))) - 1

        
        # printb(new_mask)
        small_masks[char] = new_mask



    ## then make an all 1s mask equal to the length of the substring, but longer by the amount of extra characters allowed
    default_bits = (1<<(len(substring) + EXTRA_SPACE)) - 1
    print("Default bits")
    printb(default_bits)

    ## use AND on default_bits to trim chaff
    
    def trim(input):
        #print("trim time!")
        #printb(input)
        trimmed = input & default_bits
        #printb(trimmed)
        return trimmed


    print("Small masks")
    for key in small_masks:
        print(key)
        printb(small_masks[key])

    testing_number = default_bits
    
    spot = -1
    for char in string:
        spot += 1

        if char in small_masks:
            
            testing_number = testing_number << 1
            testing_number = trim(testing_number)
            # so this part works, shifts over by one and kills the leftmost number

            #print(char + " is next")
            #printb(testing_number)
            #printb(small_masks[char])
            testing_number = testing_number | small_masks[char]
            #printb(testing_number)
            # testing_number = testing_number & small_masks[char]
            
            if testing_number < (1<<(len(substring) - 1)):
                findings[spot] = "HERE"
                pass

        else:

            #print(char + " is not in the list")
            testing_number = testing_number | default_bits
            #printb(testing_number)
        
        #printb(testing_number)
    

    print("The goal:")
    printb(1<<(len(substring)))

    print(findings)
    return findings