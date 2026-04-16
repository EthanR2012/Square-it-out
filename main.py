start = int(input("Enter start: "))
end = int(input("Enter end: "))
def square_it_out(start, end):
    squares = []
    even_squares = []
    odd_squares = []

    for i in range(start, end + 1):
        square = i ** 2
        squares.append(square)

        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
    print("Original List:", start,"to",end ,"(including)")
    print("All squares:", squares)
    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)
square_it_out(start, end)