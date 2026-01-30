def fibonacci(n):
    """
    Return a list containing the first n Fibonacci numbers.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]

    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[i - 1] + seq[i - 2])
        print(f"The {i}th Fibonacci number is: {seq[-1]}")

    return seq
fibonacci(100)
