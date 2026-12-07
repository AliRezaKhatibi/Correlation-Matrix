"""Compare a computed equicorrelation determinant with its exact formula."""
import numpy as np


def equicorrelation(n, rho):
    if isinstance(n, (bool, np.bool_)) or not isinstance(n, (int, np.integer)) or n < 2:
        raise ValueError('n must be an integer >= 2')
    if np.ndim(rho) != 0 or not np.isfinite(rho) or not -1/(n-1) <= rho <= 1:
        raise ValueError('Require -1/(n-1) <= rho <= 1')
    matrix = (1-rho)*np.eye(n) + rho*np.ones((n, n))
    exact = (1-rho)**(n-1)*(1+(n-1)*rho)
    return matrix, exact


def main():
    for n, rho in ((2.5, 0), (True, 0), (1, 0), (5, np.nan), (5, -0.3), (5, [0, 1])):
        try:
            equicorrelation(n, rho)
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid equicorrelation input accepted')
    for rho in (-0.25, 0.0, 0.5, 0.99, 1.0):
        matrix, exact = equicorrelation(5, rho)
        computed = np.linalg.det(matrix)
        np.testing.assert_allclose(computed, exact, atol=1e-12, rtol=1e-8)
        assert np.min(np.linalg.eigvalsh(matrix)) >= -1e-12
        print(f'rho={rho:5.2f}: determinant={computed:.10g}')


if __name__ == '__main__':
    main()
