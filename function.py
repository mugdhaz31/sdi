def example(a ,b):
    try:
        print(a/b)
    except ZeroDivisionError:
        print("cannot divide by zero")
    except ValueError:
        print("Invalid input")
    finally:
        print("done")
example(10,0)
  