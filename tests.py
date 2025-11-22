from efficient_janitor import efficient_janitor



def test():
    result = efficient_janitor([1.2, 1.5, 2, 1, 3, 2.5])
    print(f"Expected 4; result  {result}" )
    print ()

    result = efficient_janitor ([1.1, 1.9, 1.5, 3, 1.5])
    print(f"Expected 3; result  {result}" )
    print ()





if __name__ == "__main__":
    test()