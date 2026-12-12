"""Small NumPy quantum-channel baseline, explicit tensor-order conventions.

No quantum hardware, hidden causal channel or new physical model is used.
Only finite matrices and frozen parameters are evaluated.
"""

import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
P0 = np.array([[1, 0], [0, 0]], dtype=complex)
P1 = np.array([[0, 0], [0, 1]], dtype=complex)


def max_abs(a):
    return float(np.max(np.abs(a)))


def validate_density(rho, tol=1e-12):
    rho = np.asarray(rho, dtype=complex)
    if rho.ndim != 2 or rho.shape[0] != rho.shape[1] or rho.shape[0] == 0:
        raise ValueError("Density matrix must be nonempty and square")
    if not np.all(np.isfinite(rho)):
        raise ValueError("Density matrix has nonfinite entries")
    if max_abs(rho - rho.conj().T) > tol:
        raise ValueError("Density matrix is not Hermitian")
    if abs(np.trace(rho) - 1) > tol:
        raise ValueError("Density matrix trace is not one")
    if float(np.linalg.eigvalsh(rho).min()) < -tol:
        raise ValueError("Density matrix is not positive semidefinite")
    return rho


def validate_kraus(kraus, tol=1e-12):
    if not kraus:
        raise ValueError("A channel needs at least one Kraus operator")
    operators = [np.asarray(k, dtype=complex) for k in kraus]
    shape = operators[0].shape
    if len(shape) != 2 or any(k.shape != shape for k in operators):
        raise ValueError("Kraus operators must be matrices with the same shape")
    if any(not np.all(np.isfinite(k)) for k in operators):
        raise ValueError("Kraus operator has nonfinite entries")
    completeness = sum((k.conj().T @ k for k in operators), np.zeros((shape[1], shape[1]), complex))
    if max_abs(completeness - np.eye(shape[1])) > tol:
        raise ValueError("Kraus operators are not trace preserving")
    return operators


def channel(rho, kraus, tol=1e-12):
    operators = validate_kraus(kraus, tol)
    rho = np.asarray(rho, dtype=complex)
    if rho.shape != (operators[0].shape[1], operators[0].shape[1]):
        raise ValueError("Input matrix has incompatible dimensions")
    return sum((k @ rho @ k.conj().T for k in operators),
               np.zeros((operators[0].shape[0], operators[0].shape[0]), complex))


def dual_channel(observable, kraus, tol=1e-12):
    operators = validate_kraus(kraus, tol)
    observable = np.asarray(observable, dtype=complex)
    return sum((k.conj().T @ observable @ k for k in operators),
               np.zeros((operators[0].shape[1], operators[0].shape[1]), complex))


def partial_trace(rho, dimensions=(2, 2), keep=0):
    """Keep factor0 or1 of A tensor B; supports unnormalized Choi matrices."""
    a, b = dimensions
    rho = np.asarray(rho, dtype=complex)
    if rho.shape != (a * b, a * b) or keep not in (0, 1):
        raise ValueError("Invalid dimensions or retained subsystem")
    tensor = rho.reshape(a, b, a, b)
    if keep == 0:
        return np.trace(tensor, axis1=1, axis2=3)
    return np.trace(tensor, axis1=0, axis2=2)


def amplitude_damping(gamma):
    if not np.isfinite(gamma) or not 0 <= gamma <= 1:
        raise ValueError("Amplitude-damping probability must lie in[0,1]")
    return [np.array([[1, 0], [0, np.sqrt(1 - gamma)]], complex),
            np.array([[0, np.sqrt(gamma)], [0, 0]], complex)]


def choi(linear_map, dimension=2):
    """Unnormalized input-tensor-output Choi matrix of a linear map."""
    result = np.zeros((dimension * dimension, dimension * dimension), complex)
    for i in range(dimension):
        for j in range(dimension):
            eij = np.zeros((dimension, dimension), complex)
            eij[i, j] = 1
            result += np.kron(eij, linear_map(eij))
    return result


def amplitude_damping_unitary(gamma):
    # Validate gamma before square roots; column order is system tensor environment.
    amplitude_damping(gamma)
    s, c = np.sqrt(gamma), np.sqrt(1 - gamma)
    return np.array([[1, 0, 0, 0], [0, c, s, 0], [0, -s, c, 0], [0, 0, 0, 1]], complex)


def serial(value):
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return {"real": value.real.tolist(), "imag": value.imag.tolist()}
        return value.tolist()
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value
