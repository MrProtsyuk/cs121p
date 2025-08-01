# Common factor function
def gcd(m, n):
    while m % n != 0:
        m, n = n, m % n
    return n

# This is the elementary parent fraction class=
class Fraction:
    # Fraction methods go here.
    def __init__(self, top, bottom):
        self.num = top
        self.den = bottom

    # allows python to print the "fraction", also reduces the fraction before printing
    def __str__(self):
        # checks if both values are negative, if so then the fraction become positive
        if self.num < 0 and self.den < 0:
            self.num = abs(self.num)
            self.den = abs(self.den)
        
        common = gcd(self.num, self.den)
        self.num = self.num // common
        self.den = self.den // common

        return f"{self.num}/{self.den}"

    # allows fraction additon
    def __add__(self, other_fraction):
        num = self.num * other_fraction.den + \
                    self.den * other_fraction.num
        den = self.den * other_fraction.den
        common = gcd(num, den)
        new_num = num // common
        new_den = den // common

        return Fraction(new_num, new_den)
    
    # allows fraction subtraction
    def __sub__(self, other_fraction):
        num = self.num * other_fraction.den - \
                    self.den * other_fraction.num
        den = self.den * other_fraction.den
        common = gcd(num, den)
        new_num = num // common
        new_den = den // common

        return Fraction(new_num, new_den)
    
    # allows fraction multiplication
    def __mul__(self, other_fraction):
        num = self.num * other_fraction.num
        den = self.den * other_fraction.den
        common = gcd(num, den)
        new_num = num // common
        new_den = den // common

        return Fraction(new_num, new_den)

    # allows fraction division
    def __truediv__(self, other_fraction):
        num = self.num * other_fraction.den
        den = self.den * other_fraction.num
        common = gcd(num, den)
        new_num = num // common
        new_den = den // common

        return Fraction(new_num, new_den)

    # checks if fractions are equal to eachother 
    def __eq__(self, other_fraction):
         first_num = self.num * other_fraction.den
         second_num = self.den * other_fraction.num

         return first_num == second_num

    # checks if fractions are not equal to eachother
    def __ne__(self, other_fraction):
         first_num = self.num * other_fraction.den
         second_num = self.den * other_fraction.num

         return first_num != second_num
    
    # checks to see if the first fraction is less than the second fraction
    def __lt__(self, other_fraction):
         first_num = self.num * other_fraction.den
         second_num = self.den * other_fraction.num

         return first_num < second_num
    
    # checks to see if the first fraction is less than or equal to the second fraction
    def __le__(self, other_fraction):
         first_num = self.num * other_fraction.den
         second_num = self.den * other_fraction.num

         return first_num <= second_num

    # checks to see if the first fraction is greater than the second fraction
    def __gt__(self, other_fraction):
         first_num = self.num * other_fraction.den
         second_num = self.den * other_fraction.num

         return first_num > second_num

    # checks to see if the first fraction is greater than or equal to the second fraction
    def __ge__(self, other_fraction):
         first_num = self.num * other_fraction.den
         second_num = self.den * other_fraction.num

         return first_num >= second_num
    
# The child 
class MixedFraction(Fraction):
    # Mixed Fraction Methods go here
    def __init__(self, frac: Fraction):
        top = frac.num
        bottom = frac.den
        Fraction.__init__(self, top, bottom)
        self.whole = int(self.num / self.den)
        self.new_num = abs(self.num) % self.den

    # allows python to print a "Mixed Fraction"
    def __str__(self):
        return f"{self.whole}_({self.new_num}/{self.den})"

    # allows Mixed Fraction addition
    def __add__(self, other_fraction):
       return MixedFraction(Fraction.__add__(self, other_fraction))
    
    # allows Mixed Fraction subtraction
    def __sub__(self, other_fraction):
        return MixedFraction(Fraction.__sub__(self, other_fraction))
    
    # allows Mixed Fraction multiplication
    def __mul__(self, other_fraction):
        return MixedFraction(Fraction.__mul__(self, other_fraction))
    
    # allows Mixed Fraction division
    def __truediv__(self, other_fraction):
        return MixedFraction(Fraction.__truediv__(self, other_fraction))

    
def main():
    print("*" * 30 + "\nPrinting main() source code:\n" + "*" * 30)
    import inspect
    print(str(inspect.getsource(main)))
    print("*" * 30 + "\nPrinting main() source output:\n" + "*" * 30)
    f1 = Fraction(-10, 2)
    f2 = Fraction(-10, -3)
    f3 = Fraction(10, -4)
    f4 = Fraction(10, 5)
    f5 = f1 - f2 * f3 / f4
    print("f1: " + str(f1))
    print("f2: " + str(f2))
    print("f3: " + str(f3))
    print("f4: " + str(f4))
    print("f5: " + str(f5))
    print("isinstance(f5, Fraction): " + str(isinstance(f5, Fraction)))
    print("isinstance(f5, MixedFraction): " + str(isinstance(f5, MixedFraction)))
    m1 = MixedFraction(f1)
    m2 = MixedFraction(f2)
    m3 = MixedFraction(f3)
    m4 = MixedFraction(f4)
    m5 = m1 - m2 * m3 / m4
    print("m1: " + str(m1))
    print("m2: " + str(m2))
    print("m3: " + str(m3))
    print("m4: " + str(m4))
    print("m5: " + str(m5))
    print("isinstance(m5, Fraction): " + str(isinstance(m5, Fraction)))
    print("isinstance(m5, MixedFraction): " + str(isinstance(m5, MixedFraction)))
    print("(f5 == m5) : " + str(f5 == m5))
    print("(f5 != m5) : " + str(f5 != m5))
    print("(f1 < m2) : " + str(f1 < m2))
    print("(f2 <= m3) : " + str(f2 <= m3))
    print("(f3 > m4) : " + str(f3 > m4))
    print("(f4 >= m5) : " + str(f4 >= m5))

main()

