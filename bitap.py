from collections import defaultdict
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

    small_masks = defaultdict(lambda: ~0)
    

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


        ## BUG tape is being fed in the wrong way



        new_mask = new_mask & (1 << (len(substring))) - 1

        
        small_masks[char] = new_mask



    R = [~1 for m in range(margin + 1)]
    match_bit = 1 << len(substring)

    for i, char in enumerate(string):
        char_mask = small_masks[char]
        prev_R = R[0]

        # Update exact match state (0 errors)
        R[0] = (R[0] | char_mask) << 1

        # Update fuzzy states (1 to max_errors substitutions)
        for d in range(1, margin + 1):
            temp = R[d]
            # A prefix matches with d errors if:
            # 1. It matched with d errors and the current char matches: (R[d] | char_mask) << 1
            # 2. It matched with d-1 errors and we substitute the current char: prev_R << 1
            R[d] = ((R[d] | char_mask) & prev_R) << 1
            prev_R = temp

        # Check if the full pattern has matched within the allowed error budget
        if (R[margin] & match_bit) == 0:
            return i - len(substring) + 1

    return