N = int(input())

hours = N // 3600
seconds_from_last_hour = N - hours * 3600

print(seconds_from_last_hour)
