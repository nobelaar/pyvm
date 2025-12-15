import vm


program = ["PUSH", 1, "PUSH", 2, "PUSH", 3, "PUSH", 4, "MUL", "MUL", "MUL", "PRINT", "HALT"]

if __name__ == "__main__":
    vm = vm.VM(program)
    vm.run()
