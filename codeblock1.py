''' Optimizing two rotation angles to flip a qubit '''
import pennylane as qml
from pennylane import numpy as np

dev = qml.device('default.qubit', wires=2)


@qml.qnode(dev)
def circuit1(weights):
    qml.RX(weights[0], wires=0)
    qml.RY(weights[1], wires=1)
    qml.CNOT(wires=[0, 1])
    return qml.expval(qml.PauliZ(0) @ qml.PauliZ(1))


# circuit1 = qml.QNode(circuit1, dev)
opt = qml.GradientDescentOptimizer(0.25)

weights = np.array([0.4, 0.8], requires_grad=True)

for i in range(30):
    weights, cost = opt.step_and_cost(circuit1, weights)
    print(f"step {i}: cost: {cost}")
