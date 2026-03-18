# AI Coding Guidelines for Linked List Implementation

## Project Overview
This is a Python implementation of a singly linked list for the "Algoritmos e Estruturas de Dados I" course. The codebase demonstrates basic linked list operations with Portuguese naming conventions.

## Key Patterns and Conventions

### Naming Conventions
- Use Portuguese terms: `No` (Node), `Lista` (List), `dado` (data), `prox` (next), `inicio` (head/start)
- Method names in Portuguese: `imprimir` (print), `add` (append), `remover` (remove)
- Variables: `aux` for auxiliary pointers, `nodo` for new nodes

### Linked List Structure
- **Node Class** (`No.py`): Simple node with `dado` and `prox` attributes
- **List Class** (`Lista.py`): Maintains `inicio` as head pointer
- Operations traverse using `while aux:` loops

### Implementation Patterns

#### Adding Elements
```python
def add(self, valor):
    nodo = No(valor)
    if self.inicio == None:
        self.inicio = nodo
    else:
        aux = self.inicio
        while aux.prox:
            aux = aux.prox
        aux.prox = nodo
```
- Always append to the end of the list
- Handle empty list case first
- Traverse to find the last node

#### Printing the List
```python
def imprimir(self):
    print("------------------")
    print("Lista Encadeada por ordem de chegada")
    if self.inicio is None:
        print("Lista Vazia!")
    else:
        aux = self.inicio
        while aux: 
            print(aux.dado)
            aux = aux.prox
```
- Print header with separators
- Check for empty list
- Iterate through all nodes printing `dado`

#### Removing Elements
- Check if list is empty
- Handle removal of head node separately
- Traverse to find node to remove (implementation incomplete in codebase)

### Development Workflow
- Run with `python main.py` to test operations
- No build system or tests - direct Python execution
- Focus on educational clarity over optimization

### Common Operations
- Use auxiliary pointers (`aux`) for traversal
- Always check `self.inicio is None` for empty list
- Print list after modifications for verification
- Follow the append-only pattern established in `add` method</content>
<parameter name="filePath">c:\Users\WILLIAMWINCKPEREIRA\Documents\2026_1_Algoritmos_Estruturas_Dados_I_manha-main\Aula01-ListaEncadeada\.github\copilot-instructions.md