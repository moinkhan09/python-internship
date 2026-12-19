mode = "Global Mode"

def outer_function():
    mode = "Outer Mode"

    def inner_function():
        mode = "Inner Mode"
        print("Inner function:", mode)

    inner_function()

    print("Outer function:", mode)


outer_function()

print("Global scope:", mode)
