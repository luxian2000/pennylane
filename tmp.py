import pennylane as qml

dev = qml.device('default.qubit', wires=2)

@qml.qnode(dev)
def reset_entangled():
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0, 1])     # 创建 |Φ⁺> = (|00> + |11>)/√2
    qml.reset(wires=0)         # 重置第 0 位 → 系统变为 |00>
    return qml.state()

print(reset_entangled())
# 输出: [1. 0. 0. 0.] → 成功破坏纠缠并重置