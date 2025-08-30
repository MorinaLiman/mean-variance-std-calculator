# This entrypoint file to be used in development. Start by reading README.md
import mean_var_std

data = [0, 1, 2, 3, 4, 5, 6, 7, 8]

result = mean_var_std.calculate(data)
print(result)
