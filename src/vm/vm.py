from alu import ALU

class VM:
    def __init__(self, program):
        self.stack = []
        self.pc = 0
        self.program = program
        self.running = True
        self.status = "RUNNING"
        self.flags = {
            "carry": False,
            "zero": False,
            "negative": False,
            "overflow": False
        }
        self.alu = ALU()


    def run(self):
        print("Program", self.program)
        while self.running:
            # print("Stack", self.stack)
            instruction = self.program[self.pc]
            self.execute(instruction)

    def execute(self, instruction):
        if instruction == "HALT":
            self.running = False
        elif instruction == "PUSH":
            self.pc += 1
            self.stack.append(self.program[self.pc])
            self.pc += 1
        elif instruction == "POP":
            self.stack.pop()
            self.pc += 1
        elif instruction == "ADD":
            result, flags = self.alu.sum(self.stack.pop(), self.stack.pop())
            self.stack.append(result)
            self.flags = flags
            self.pc += 1
        elif instruction == "PRINT":
            print(self.stack.pop())
            self.pc += 1
        elif instruction == "DROP":
            self.stack.pop()
            self.pc += 1
        elif instruction == "DUP":
            self.stack.append(self.stack[-1])
            self.pc += 1
        elif instruction == "DIV":
            result, flags = self.alu.div(self.stack.pop(), self.stack.pop())
            self.stack.append(result)
            self.flags = flags
            self.pc += 1
        elif instruction == "MUL":
            result, flags = self.alu.mul(self.stack.pop(), self.stack.pop())
            self.stack.append(result)
            self.flags = flags
            self.pc += 1
        elif instruction == "SUB":
            result, flags = self.alu.sub(self.stack.pop(), self.stack.pop())
            self.stack.append(result)
            self.flags = flags
            self.pc += 1
        elif instruction == "JUMP":
            self.pc = self.stack.pop()
        elif instruction == "JUMPZ":
            if self.flags["zero"]:
                self.pc = self.stack.pop()
            else:
                self.stack.pop()
                self.pc += 1
        elif instruction == "EQ":
            result, flags = self.alu.eq(self.stack.pop(), self.stack.pop())
            self.stack.append(result)
            self.flags = flags
            self.pc += 1
        else:
            self.status = "ERROR"
            raise Exception("Unknown instruction: " + instruction)
            