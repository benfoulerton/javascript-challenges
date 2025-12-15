def sum_array(arr):
    total = 0
    for num in arr:
        total = total + num
    return total

print(sum_array([1, 2, 3, 4]))  # Should print 10
print(sum_array([10, 20, 30]))  # Should print 60