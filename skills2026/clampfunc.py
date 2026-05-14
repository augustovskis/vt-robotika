def clamp(maxx, minn, val):
    return max(min(maxx, val), minn)

print(clamp(100, -100, 5))
print(clamp(100, -100, -101))
print(clamp(100, -100, -100))
print(clamp(100, -100, 120000))
print(clamp(100, -100, 500))