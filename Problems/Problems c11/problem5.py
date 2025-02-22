class Complex:
    def __init__(self, real, imaginary , z):
        self.real = real
        self.imaginary = imaginary
        self.z= z
    # Addition of two complex numbers
    def __add__(self, c2):
        return Complex(self.real + c2.real, self.imaginary + c2.imaginary , self.z + c2.z)

    # Multiplication of two complex numbers
    def __mul__(self, c2):
        result = (self.real * c2.real) + (self.imaginary * c2.imaginary) + (self.z * c2.z)
        return result

    # String representation of the complex number
    def __str__(self):
        return f"Vector ({self.real} , {self.imaginary} , {self.z})"

c1 = Complex(1, 2 , 4)
c2 = Complex(3, 7 , 5)

# Addition
print("Addition:", c1 + c2)

# Multiplication
print("Multiplication:", c1 * c2)
