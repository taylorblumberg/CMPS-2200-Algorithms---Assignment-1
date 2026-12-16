"""
CMPS 2200  Assignment 1.
See assignment-01.pdf for details.

Taylor Blumberg
"""
# no imports needed.

def foo(x):
    ### TODO
    if x <= 1:
        return x
    else:
        ra = foo(x-1)
        rb = foo(x-2)
        return ra+rb

def longest_run(mylist, key):
    ### TODO
    longest = 0 #constant time
    count = 0 #constant time
    for i in mylist: # n
        if i == key: #all of this is constant time
            count += 1
            if count > longest:
                longest = count
        else:
            count = 0

    return longest #constant time


class Result:
    """ done """
    def __init__(self, left_size, right_size, longest_size, is_entire_range):
        self.left_size = left_size              # the length of the longest run on left side of input
                                                # eg, with a key of 12, [12 12 3] has left_size of 2 
        self.right_size = right_size            # length of longest run on right side of input
                                                # eg, key 12, [3 12 12] has right_size of 2
        self.longest_size = longest_size        # length of longest run in input
                                                # eg, [12 12 4 12 12 12]: longest_size is 3
        self.is_entire_range = is_entire_range  # True if the entire input matches the key
        
    def __repr__(self):
        return('longest_size=%d left_size=%d right_size=%d is_entire_range=%s' %
              (self.longest_size, self.left_size, self.right_size, self.is_entire_range))
    
    
def longest_run_recursive(mylist, key):
    #using [3, 12, 12, 12, 4] to figure this out
    #figured out that left_size doesn't mean "longest in the left side" but rather longest from the left EDGE and vice versa with right_size... that caused some confusion
    
    #base case; list length should never be less than 1 I think
    if len(mylist) == 1: #this whole thing is constant-time
        if mylist[0] == key:
            return Result(1, 1, 1, True)
        else:
            return Result(0, 0, 0, False)
    else:
        #splitting list and running recursion
        left_side = mylist[:len(mylist)//2] # n/2 time because creating a new list
        left_result = longest_run_recursive(left_side, key) #recursive call log(n) time (splitting in half each time, log base 2? idk tbh that's just a guess)
        right_side = mylist[len(mylist)//2:] # n/2 time because creating a new list
        right_result = longest_run_recursive(right_side, key) 

        #everything below this is constant-time
        middle = left_result.right_size + right_result.left_size

        #initialize these prevent nameErrors, then check to see if they need to be changed
        l_size = left_result.left_size
        r_size = right_result.right_size
        if left_result.is_entire_range:
            l_size = left_result.longest_size + right_result.left_size
        if right_result.is_entire_range:
            r_size = right_result.longest_size + left_result.right_size
            
        longest_in_combined = max(l_size, middle, r_size) #"in_combined" to signify that longest run after "re-combining" the left and right sides

        return Result(l_size, r_size, longest_in_combined, left_result.is_entire_range and right_result.is_entire_range)