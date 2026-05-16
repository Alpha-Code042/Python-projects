count = 0
def outer():
      # global count
      count = 2
      count += 1
      return count


result = outer()
print(result)