'''
this is an exersice code
'''
import numpy as np
import pennylane as qml
import torch 
from functools import partial

shots_list = [5, 10, 1000]
dev = qml.device('default.qubit', wires=2, shots=shots_list)

@qml.qnode(dev, interface="numpy") 
def circuit(x):
    '''
    an example
    '''
    qml.RX(x, wires=0)
    qml.CNOT(wires=[0, 1])
    return qml.expval(qml.PauliZ(0) @ qml.PauliX(1)), qml.expval(qml.PauliZ(0))


@qml.qnode(dev, interface="numpy")
def my_circuit(x, y):
    """
    an example
    """
    qml.RX(x, 0)
    qml.RY(y, 1)
    qml.CNOT(wires=[1, 0])
    return qml.expval(qml.PauliX(0) @ qml.PauliZ(1))


@qml.qnode(dev, diff_method="parameter-shift")
def my1_circuit(x, y):
    """
    an example
    """
    qml.RX(x, wires=0)
    qml.RY(y, wires=1)
    return qml.probs(wires=0)


dev2 = qml.device("default.qubit", wires=2)

@partial(qml.set_shots, shots=1000) 
@qml.qnode(dev2)  
def circuit2():
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0, 1])
    return qml.sample(qml.PauliZ(0)), qml.sample(qml.PauliZ(1))


fig, ax = qml.draw_mpl(circuit2)()
print(qml.draw(circuit2)())
