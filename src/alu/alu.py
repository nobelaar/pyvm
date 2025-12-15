class ALU:
    def sum(self, a, b):
        flags = {
            "carry": False,
            "zero": False,
            "negative": False,
            "overflow": False
        }
        result = a + b
        if result > 255:
            flags["carry"] = True
        if result == 0:
            flags["zero"] = True
        if result < 0:
            flags["negative"] = True
        if result > 255:
            flags["overflow"] = True
        return result, flags
    
    def sub(self, a, b):
        flags = {
            "carry": False,
            "zero": False,
            "negative": False,
            "overflow": False
        }
        result = a - b
        if result > 255:
            flags["carry"] = True
        if result == 0:
            flags["zero"] = True
        if result < 0:
            flags["negative"] = True
        if result > 255:
            flags["overflow"] = True
        return result, flags
    
    def mul(self, a, b):
        flags = {
            "carry": False,
            "zero": False,
            "negative": False,
            "overflow": False
        }
        result = a * b
        if result > 255:
            flags["carry"] = True
        if result == 0:
            flags["zero"] = True
        if result < 0:
            flags["negative"] = True
        if result > 255:
            flags["overflow"] = True
        return result, flags
    
    def div(self, a, b):
        flags = {
            "carry": False,
            "zero": False,
            "negative": False,
            "overflow": False
        }
        result = a / b
        if result > 255:
            flags["carry"] = True
        if result == 0:
            flags["zero"] = True
        if result < 0:
            flags["negative"] = True
        if result > 255:
            flags["overflow"] = True
        return result, flags
    def eq(self, a, b):
        if (a ==  b):
            flags = {
                "carry": False,
                "zero": False,
                "negative": False,
                "overflow": False
            }
            return 1, flags
        else:
            flags = {
                "carry": False,
                "zero": True,
                "negative": False,
                "overflow": False
            }
            return 0, flags