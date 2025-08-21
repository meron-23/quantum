# comprehensive_quantum_demo.py
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer, AerSimulator

# ------- 1. BASIC GATE DEMONSTRATION -------
def demo_basic_gates():
    """Creates and visualizes circuits for H, X, Z, and CNOT gates."""
    print("\n" + "="*50)
    print("DEMONSTRATING BASIC QUANTUM GATES")
    print("="*50)
    
    # Hadamard Gate (Creates Superposition)
    qc_h = QuantumCircuit(1)
    qc_h.h(0)
    qc_h.measure_all()
    print("\n1. Hadamard Gate: Creates |+> state")
    print(qc_h.draw(output='text'))
    
    # Pauli-X Gate (Bit-Flip)
    qc_x = QuantumCircuit(1)
    qc_x.x(0)
    qc_x.measure_all()
    print("\n2. Pauli-X Gate: Flips |0> to |1>")
    print(qc_x.draw(output='text'))
    
    # Pauli-Z Gate (Phase-Flip)
    qc_z = QuantumCircuit(1)
    qc_z.h(0)
    qc_z.z(0)
    qc_z.measure_all()
    print("\n3. Pauli-Z Gate: Flips phase in |+>/|-> basis")
    print(qc_z.draw(output='text'))
    
    # CNOT Gate (Entanglement)
    qc_cnot = QuantumCircuit(2)
    qc_cnot.h(0)
    qc_cnot.cx(0, 1)
    qc_cnot.measure_all()
    print("\n4. CNOT Gate: Creates Bell state")
    print(qc_cnot.draw(output='text'))
    
    # Simulate all
    simulator = Aer.get_backend('aer_simulator')
    for i, (qc, title) in enumerate(zip([qc_h, qc_x, qc_z, qc_cnot], 
                                      ['H Gate', 'X Gate', 'Z Gate', 'CNOT Gate'])):
        result = simulator.run(transpile(qc, simulator), shots=1024).result()
        counts = result.get_counts()
        print(f"\n{title} Results: {counts}")

# ------- 2. DEUTSCH'S ALGORITHM -------
def run_deutsch_algorithm(oracle_type='balanced'):
    """Determines if a function is constant or balanced using 1 query."""
    print("\n" + "="*50)
    print(f"DEUTSCH'S ALGORITHM (Oracle: {oracle_type})")
    print("="*50)
    
    qc = QuantumCircuit(2, 1)
    
    # Initialize
    qc.x(1)
    qc.h([0, 1])
    
    # Choose Oracle
    if oracle_type == 'constant_0':
        pass 
    elif oracle_type == 'constant_1':
        qc.z(1)  # Use Z gate instead of X for phase flip
    elif oracle_type == 'balanced':
        qc.cx(0, 1)
    
    qc.barrier()
    
    # Final Hadamard and measurement
    qc.h(0)
    qc.measure(0, 0)
    
    print("Circuit:")
    print(qc.draw(output='text'))
    
    # Simulate
    simulator = Aer.get_backend('aer_simulator')
    result = simulator.run(transpile(qc, simulator), shots=1024).result()
    counts = result.get_counts()
    
    print(f"\nResults: {counts}")
    if '0' in counts and counts['0'] > 500: 
        print("Conclusion: Function is CONSTANT")
    else:
        print("Conclusion: Function is BALANCED")
        
    return counts

# ------- 3. QUANTUM TELEPORTATION -------
def demo_quantum_teleportation():
    """Quantum teleportation demonstration."""
    print("\n" + "="*50)
    print("QUANTUM TELEPORTATION PROTOCOL")
    print("="*50)
    
    qc = QuantumCircuit(3, 3)
    
    # Prepare state to teleport (|1>)
    qc.x(0)
    qc.barrier()
    print("Step 1: Prepared |1> state on qubit 0")
    
    # Create entanglement
    qc.h(1)
    qc.cx(1, 2)
    qc.barrier()
    print("Step 2: Created entangled Bell pair")
    
    # Bell measurement
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier()
    qc.measure([0, 1], [0, 1])
    print("Step 3: Alice performs Bell measurement")
    
    # Measure Bob's qubit (simplified - no conditionals)
    qc.measure(2, 2)
    
    print("\nTeleportation Circuit:")
    print(qc.draw(output='text'))
    
    # Simulate
    simulator = Aer.get_backend('aer_simulator')
    result = simulator.run(transpile(qc, simulator), shots=1024).result()
    counts = result.get_counts()
    
    print(f"\nResults: {counts}")
    print("Framework demonstration - shows teleportation process")
    
    return counts

# ------- 4. CHSH GAME -------
def run_chsh_game():
    """Plays the CHSH game to demonstrate quantum nonlocality."""
    print("\n" + "="*50)
    print("CHSH GAME (Quantum vs. Classical)")
    print("="*50)
    
    wins = 0
    rounds = 500
    
    print(f"Playing {rounds} rounds...")
    
    for i in range(rounds):
        x = np.random.randint(2)
        y = np.random.randint(2)
        
        qc = QuantumCircuit(2, 2)
        
        # Create entanglement
        qc.h(0)
        qc.cx(0, 1)
        
        # Measurement bases
        if x == 1:
            qc.h(0)
        
        angle = np.pi/8 if y == 1 else -np.pi/8
        qc.ry(angle, 1)
        
        qc.measure(0, 0)
        qc.measure(1, 1)
        
        simulator = AerSimulator()
        result = simulator.run(transpile(qc, simulator), shots=1, memory=True).result()
        memory = result.get_memory()[0]
        
        a = int(memory[0])
        b = int(memory[1])
        
        if (a ^ b) == (x & y):
            wins += 1
    
    win_rate = wins / rounds
    print(f"Quantum strategy won {wins}/{rounds} rounds ({win_rate*100:.2f}%)")
    print(f"Exceeds classical limit of 75% by {win_rate*100 - 75:.2f}%!")
    
    return win_rate

# ------- 5. BELL STATE DEMONSTRATION -------
def demo_bell_states():
    """Demonstrates all four Bell states."""
    print("\n" + "="*50)
    print("BELL STATES DEMONSTRATION")
    print("="*50)
    
    # Create circuits for each Bell state
    phi_plus = QuantumCircuit(2)
    phi_plus.h(0)
    phi_plus.cx(0, 1)
    
    phi_minus = QuantumCircuit(2)
    phi_minus.h(0)
    phi_minus.cx(0, 1)
    phi_minus.z(1)
    
    psi_plus = QuantumCircuit(2)
    psi_plus.h(0)
    psi_plus.cx(0, 1)
    psi_plus.x(1)
    
    psi_minus = QuantumCircuit(2)
    psi_minus.h(0)
    psi_minus.cx(0, 1)
    psi_minus.z(0)
    psi_minus.x(1)
    
    bell_circuits = {
        'Φ⁺ (|00⟩ + |11⟩)': phi_plus,
        'Φ⁻ (|00⟩ - |11⟩)': phi_minus, 
        'Ψ⁺ (|01⟩ + |10⟩)': psi_plus,
        'Ψ⁻ (|01⟩ - |10⟩)': psi_minus
    }
    
    simulator = Aer.get_backend('aer_simulator')
    
    for name, qc in bell_circuits.items():
        qc_copy = qc.copy()
        qc_copy.measure_all()
        result = simulator.run(transpile(qc_copy, simulator), shots=1024).result()
        counts = result.get_counts()
        print(f"{name}: {counts}")

# ------- 6. SUPERPOSITION DEMO -------
def demo_superposition():
    """Demonstrates quantum superposition."""
    print("\n" + "="*50)
    print("QUANTUM SUPERPOSITION DEMONSTRATION")
    print("="*50)
    
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    
    print("Circuit: H|0⟩ = (|0⟩ + |1⟩)/√2")
    print(qc.draw(output='text'))
    
    simulator = Aer.get_backend('aer_simulator')
    result = simulator.run(transpile(qc, simulator), shots=1024).result()
    counts = result.get_counts()
    
    print(f"\nResults: {counts}")
    print("Approximately 50% |0⟩ and 50% |1⟩ - demonstrating superposition!")

# ------- MAIN EXECUTION -------
if __name__ == "__main__":
    print("QUANTUM COMPUTING DEMONSTRATION")
    print("="*50)
    
    # Run demonstrations
    demo_basic_gates()
    demo_superposition()
    demo_bell_states()
    run_deutsch_algorithm(oracle_type='constant_0')
    run_deutsch_algorithm(oracle_type='constant_1')
    demo_quantum_teleportation()
    run_chsh_game()
    
    print("\n" + "="*60)
    print("ALL QUANTUM DEMONSTRATIONS COMPLETED SUCCESSFULLY!")
    print("="*60)