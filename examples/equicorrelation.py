"""Compare a computed equicorrelation determinant with its exact formula."""
import numpy as np


def equicorrelation(n, rho):
    if n < 2 or not -1/(n-1) <= rho <= 1:
        raise ValueError('Require n >= 2 and -1/(n-1) <= rho <= 1')
    matrix = (1-rho)*np.eye(n) + rho*np.ones((n, n))
    exact = (1-rho)**(n-1)*(1+(n-1)*rho)
    return matrix, exact


def main():
    for rho in (-0.25, 0.0, 0.5, 0.99, 1.0):
        matrix, exact = equicorrelation(5, rho)
        computed = np.linalg.det(matrix)
        np.testing.assert_allclose(computed, exact, atol=1e-12, rtol=1e-8)
        assert np.min(np.linalg.eigvalsh(matrix)) >= -1e-12
        print(f'rho={rho:5.2f}: determinant={computed:.10g}')


if __name__ == '__main__':
    main()
