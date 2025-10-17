from numbers import Number
from numbers import Integral


class Polynomial:

    def __init__(self, coefs):
        # 去除前导零，但保留零多项式
        if not coefs:
            coefs = (0,)
        else:
            # 转换为列表并去除前导零
            coefs_list = list(coefs)
            while len(coefs_list) > 1 and coefs_list[-1] == 0:
                coefs_list.pop()
            coefs = tuple(coefs_list)
        self.coefficients = coefs

    def degree(self):
        return len(self.coefficients) - 1

    def __str__(self):
        coefs = self.coefficients
        terms = []

        if coefs[0]:
            terms.append(str(coefs[0]))
        if self.degree() and coefs[1]:
            terms.append(f"{'' if coefs[1] == 1 else coefs[1]}x")

        terms += [f"{'' if c == 1 else c}x^{d}"
                  for d, c in enumerate(coefs[2:], start=2) if c]

        return " + ".join(reversed(terms)) or "0"

    def __repr__(self):
        return self.__class__.__name__ + "(" + repr(self.coefficients) + ")"

    def __eq__(self, other):
        return isinstance(other, Polynomial) and \
            self.coefficients == other.coefficients

    def __add__(self, other):
        if isinstance(other, Polynomial):
            common = min(self.degree(), other.degree()) + 1
            coefs = tuple(a + b for a, b in zip(self.coefficients,
                                                other.coefficients))
            coefs += self.coefficients[common:] + other.coefficients[common:]
            return Polynomial(coefs)
        elif isinstance(other, Number):
            return Polynomial((self.coefficients[0] + other,)
                              + self.coefficients[1:])
        else:
            return NotImplemented

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, Polynomial):
            common = min(self.degree(), other.degree()) + 1
            coefs = tuple(a - b for a, b in zip(self.coefficients,
                                                other.coefficients))
            # 处理剩余部分
            if len(self.coefficients) > common:
                coefs += self.coefficients[common:]
            if len(other.coefficients) > common:
                coefs += tuple(-c for c in other.coefficients[common:])
            return Polynomial(coefs)
        elif isinstance(other, Number):
            return Polynomial((self.coefficients[0] - other,)
                              + self.coefficients[1:])
        else:
            return NotImplemented

    def __rsub__(self, other):
        if isinstance(other, Number):
            # other - self = - (self - other)
            return -(self - other)
        else:
            return NotImplemented

    def __neg__(self):
        return Polynomial(tuple(-c for c in self.coefficients))

    def __mul__(self, other):
        if isinstance(other, Polynomial):
            deg1 = len(self.coefficients) - 1
            deg2 = len(other.coefficients) - 1
            result_deg = deg1 + deg2
            result_coefs = [0] * (result_deg + 1)

            for i, coef1 in enumerate(self.coefficients):
                for j, coef2 in enumerate(other.coefficients):
                    result_coefs[i + j] += coef1 * coef2

            return Polynomial(tuple(result_coefs))
        elif isinstance(other, Number):
            return Polynomial(tuple(c * other for c in self.coefficients))
        else:
            return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __pow__(self, power):
        if not isinstance(power, Integral) or power < 0:
            raise ValueError("Power must be a non-negative integer")

        if power == 0:
            return Polynomial((1,))

        result = Polynomial((1,))
        for _ in range(power):
            result = result * self
        return result

    def __call__(self, x):
        # 使用霍纳方法计算多项式值
        result = 0
        for coef in reversed(self.coefficients):
            result = result * x + coef
        return result

    def dx(self):
        """返回该多项式的导数"""
        if len(self.coefficients) <= 1:
            return Polynomial((0,))

        # 导数系数：对于多项式 a₀ + a₁x + a₂x² + ... + aₙxⁿ
        # 导数为：a₁ + 2a₂x + 3a₃x² + ... + naₙxⁿ⁻¹
        derivative_coefs = [i * coef for i, coef in enumerate(self.coefficients[1:], start=1)]
        return Polynomial(tuple(derivative_coefs))


def derivative(poly):
    """返回多项式的导数（函数版本）"""
    return poly.dx()