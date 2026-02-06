
#this need to stay on top to make sure it passes through proeprly
class ListDivideException(Exception):
    pass

# list_divide (list of numbers, divide = 2)
# default of divide is 2
# numbers is going to be list

def list_divide(numbers,divide=2):
    count = 0
    for n in numbers:
        if n % divide == 0:
            count += 1
    return count

def test_list_divide():
    try:
        # The != will trigger and raise to ListDivideException

        #test 1
        if list_divide([1,2,3,4,5]) !=2:
            raise ListDivideException ("Test 1 Failed")
        #test 2
        if list_divide([2,4,6,8,10]) !=5:
            raise ListDivideException ("Test 2 Failed")
        #test 3
        if list_divide([30,54,63,98,100],10) !=2:
            raise ListDivideException ("Test 3 Failed")
        #test 4
        if list_divide([]) !=0:
            raise ListDivideException ("Test 4 Failed")
        #test 5
        if list_divide([1,2,3,4,5],1) !=5:
            raise ListDivideException ("Test 5 Failed")

    except ListDivideException as testnum:
        print(f"Error occured at {testnum}")

#test = list_divide([30,54,63,98,100],10)
#print(test)

if __name__ == "__main__":
    test_list_divide()