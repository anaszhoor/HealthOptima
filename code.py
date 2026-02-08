pip install qiskit qiskit-nature
pip install qiskit-aer

from qiskit import Aer
from qiskit.algorithms import VQE
from qiskit.algorithms.optimizers import COBYLA
from qiskit.circuit.library import TwoLocal

from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.algorithms import GroundStateEigensolver

driver = PySCFDriver(
    atom="H 0 0 0; H 0 0 0.735",
    basis="sto3g"
)
problem = driver.run()

mapper = JordanWignerMapper()
hamiltonian = problem.hamiltonian

ansatz = TwoLocal(
    rotation_blocks="ry",
    entanglement_blocks="cz",
    reps=2
)

optimizer = COBYLA(maxiter=100)
backend = Aer.get_backend("aer_simulator_statevector")

vqe = VQE(ansatz, optimizer=optimizer, quantum_instance=backend)

solver = GroundStateEigensolver(mapper, vqe)
result = solver.solve(problem)

print("Ground State Energy:", result.total_energies[0])

# Lower energy values indicate stronger molecular stability,
# which can correlate with better binding affinity.