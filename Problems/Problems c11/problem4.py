class Complex:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    # Addition of two complex numbers
    def __add__(self, c2):
        return Complex(self.real + c2.real, self.imaginary + c2.imaginary)

    # Multiplication of two complex numbers
    def __mul__(self, c2):
        real_part = (self.real * c2.real) - (self.imaginary * c2.imaginary)
        imaginary_part = (self.real * c2.imaginary) + (self.imaginary * c2.real)
        return Complex(real_part, imaginary_part)

    # String representation of the complex number
    def __str__(self):
        return f"{self.real} + {self.imaginary}i"

c1 = Complex(1, 2)
c2 = Complex(3, 7)

# Addition
print("Addition:", c1 + c2)

# Multiplication
print("Multiplication:", c1 * c2)
