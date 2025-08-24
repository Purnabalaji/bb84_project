import numpy as np
import qutip as qt
import random

RECTILINEAR_BASIS = 0
DIAGONAL_BASIS = 1

def generate_bb84_key(message_length, eavesdropper_present=False):
    """
    Generates a shared key using BB84 protocol (simulated).
    Returns the final shared key (string of '0'/'1').
    """

    m = 6 * message_length  # length of random sequences
    
    # Alice generates random bits and basis
    alice_bits = np.random.randint(2, size=m)
    alice_bases = np.random.randint(2, size=m)

    # Bob generates random basis
    bob_bases = np.random.randint(2, size=m)

    # Alice prepares qubits
    qubits = []
    for i in range(m):
        if alice_bases[i] == RECTILINEAR_BASIS:
            qubits.append(qt.basis(2, alice_bits[i]))
        else:
            if alice_bits[i] == 0:
                qubits.append((qt.basis(2,0)+qt.basis(2,1)).unit())
            else:
                qubits.append((qt.basis(2,0)-qt.basis(2,1)).unit())

    # Simulate Eve intercept-resend if present
    if eavesdropper_present:
        eve_bases = np.random.randint(2, size=m)
        eve_results = []
        for i in range(m):
            eve_basis = eve_bases[i]
            if eve_basis == RECTILINEAR_BASIS:
                eve_results.append(np.random.choice([0,1], p=[abs(qubits[i][0,0])**2, abs(qubits[i][1,0])**2]))
            else:
                H = (1/np.sqrt(2)) * np.array([[1,1],[1,-1]])
                qubit_in_diagonal = H @ np.array([qubits[i][0,0], qubits[i][1,0]])
                prob_0 = abs(qubit_in_diagonal[0])**2
                eve_results.append(np.random.choice([0,1], p=[prob_0, 1-prob_0]))

            # Eve resends according to her result in her basis
            if eve_basis == RECTILINEAR_BASIS:
                qubits[i] = qt.basis(2, eve_results[-1])
            else:
                if eve_results[-1] == 0:
                    qubits[i] = (qt.basis(2,0)+qt.basis(2,1)).unit()
                else:
                    qubits[i] = (qt.basis(2,0)-qt.basis(2,1)).unit()

    # Bob measures qubits in his basis
    bob_results = []
    for i in range(m):
        if bob_bases[i] == RECTILINEAR_BASIS:
            prob0 = abs(qubits[i][0,0])**2
            bob_results.append(np.random.choice([0,1], p=[prob0, 1-prob0]))
        else:
            H = (1/np.sqrt(2)) * np.array([[1,1],[1,-1]])
            qubit_in_diag = H @ np.array([qubits[i][0,0], qubits[i][1,0]])
            prob0 = abs(qubit_in_diag[0])**2
            bob_results.append(np.random.choice([0,1], p=[prob0, 1-prob0]))

    # Sifting phase (keep only where bases match)
    sifted_key = [bob_results[i] for i in range(m) if alice_bases[i] == bob_bases[i]]

    # Final key is length of message
    final_key = ''.join(map(str, sifted_key[:message_length]))
    return final_key
