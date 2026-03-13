class MyMath:

    def calculate(self, operation, n):

        if operation == "sum":
            return sum(range(1, n+1))

        elif operation == "prime":
            primes = []
            num = 2
            while len(primes) < n:
                for i in range(2, num):
                    if num % i == 0:
                        break
                else:
                    primes.append(num)
                num += 1
            return primes

        elif operation == "fibonacci":
            a, b = 0, 1
            series = []
            for i in range(n):
                series.append(a)
                a, b = b, a+b
            return series

        elif operation == "factorial":
            fact = 1
            for i in range(1, n+1):
                fact *= i
            return fact

        else:
            return "Invalid Operation"


# main program
math = MyMath()

print("Sum:", math.calculate("sum", 10))
print("Prime:", math.calculate("prime", 5))
print("Fibonacci:", math.calculate("fibonacci", 7))
print("Factorial:", math.calculate("factorial", 5))