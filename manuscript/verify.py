"""Exact examples for the hyperbola and the paired linear layers."""
from fractions import Fraction as Q
from itertools import product
import json


def hyperbola():
    values = []
    for x, y, a, b in product((-1, 0, 1), repeat=4):
        g, h, v, w = Q(x, 8), Q(y, 8), 1 + Q(a, 8), -1 + Q(b, 8)
        disc = (g*w + h*v)**2 - 4*v*w*(g*h - 1)
        assert disc == (g*w - h*v)**2 + 4*v*w < 0
        values.append(disc)
    return {"count": len(values), "maximum_discriminant": str(max(values))}


def paired(widths):
    k = min(widths[1::2])
    n = len(widths)  # includes output weight
    assert n % 2 == 0
    ex = [1] + [0]*(widths[0]-1)
    samples = [[0]*k, list(range(1, k+1)), [(-1)**i for i in range(k)]]
    samples += [[int(i == j) for i in range(k)] for j in range(k)]
    for z in samples:
        matrices = []
        for j, (rows, cols) in enumerate(zip(widths, widths[1:]+[1]), 1):
            matrix = [[0]*cols for _ in range(rows)]
            for i in range(k):
                if j % 2:
                    matrix[0][i] = -z[i] if j == 1 else z[i]
                else:
                    matrix[i][0] = z[i]
            matrices.append(matrix)
        value = [1]
        for matrix in reversed(matrices):
            assert len(matrix[0]) == len(value)
            value = [sum(a*b for a, b in zip(row, value)) for row in matrix]
        assert value == [-v*sum(t*t for t in z)**(n//2) for v in ex]
    return {"input_and_hidden_widths": widths, "k": k, "vectors": len(samples)}


if __name__ == "__main__":
    cases = [[1, 1], [1, 4, 1, 3], [2, 5, 2, 4, 3, 6], [20, 30], [20, 30, 30, 30]]
    print(json.dumps({"hyperbola": hyperbola(), "matrix_products": [paired(w) for w in cases]},
                     sort_keys=True, indent=2))
