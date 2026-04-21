def not_string(str):
    """
        Given a string, return a new string where "not" has been added to the front.
        However, if the string already begins with "not", return the string unchanged.
        not_string("cat") returns "notcat"
        not_string("not") returns not
    """
    if 'not' in str:
        return str
    new_str='not'+str
    return new_str

assert not_string("cat") == "notcat", 'not_string("cat") expected notcat'
print("correct")
assert not_string("not") == 'not', 'not_string("not") expected not'
print("correct")
print("-" * 20)

def swap(lst):
    """
        Given a list, find the minimum element in the list and swap it with the first
        element in the list. Return the list.
        swap([5,4,3,2,1]) returns [1, 4, 3, 2, 5]
    """
    tmp=lst[0]
    min_index=0
    for i in range(len(lst)):
        if lst[i] < lst[min_index]:
            min_index=i
    lst[0]=lst[min_index]
    lst[min_index]=tmp
    return lst

assert swap([5,4,3,2,1]) == [1, 4, 3, 2, 5], 'wrong'
print("Correct")
print("-" * 20)

def count_spaces(string):
    """
        Use comprehension to count the number of spaces in a string.
        *** Important: your code must use comprehensions and should not be more than
        two lines of code including the return statement ***
        count_spaces("the cow jumped over the moon") returns 5
    """
    num_spaces=len([x for x in string if x==' '])
    return num_spaces
count_spaces("the cow jumped over the moon")


def sum67(nums):
    '''
        Return the sum of the numbers in the array, except ignore sections
        of numbers starting with a 6 and extending to the next 7
        (every 6 will be followed by at least one 7).
        Return 0 for no numbers.
        sum67([1, 2, 2]) → 5
        sum67([1, 2, 2, 6, 99, 99, 7]) → 5
        sum67([1, 1, 6, 7, 2]) → 4
    '''
    sum=0
    i=0
    while i<len(nums):
        if nums[i]==6:
            while nums[i]!=7:
                i+=1
            i+=1 #skips 7
        else:
            sum+=nums[i]
            i+=1
    return sum


def minmaxdiff(nums):
    """
        Given an array length 1 or more of ints, return the difference between the largest
        and smallest values in the array.
        minmaxdiff([1,2,3,4,5]) returns 4
    """
    min_val=min(nums)
    max_val=max(nums)
    diff=max_val-min_val
    return diff