
import sys

variables = {}


def execute(code):

    i = 0

    while i < len(code):

        line = code[i].strip()

        # Ignore empty lines
        if line == "":
            i += 1
            continue


        # ============================================
        # PRINT
        # ============================================

        if line.startswith("chal bata"):

            content = line.replace("chal bata", "").strip()

            try:
                print(eval(content, {}, variables))

            except:
                print(content.replace('"', ""))


        # ============================================
        # VARIABLE
        # ============================================

        elif line.startswith("peg"):

            statement = line.replace("peg", "").strip()

            name, value = statement.split("=", 1)

            name = name.strip()
            value = value.strip()

            try:
                variables[name] = eval(value, {}, variables)

            except:
                variables[name] = value.replace('"', "")


        # ============================================
        # INPUT
        # ============================================

        elif line.startswith("lele"):

            var_name = line.replace("lele", "").strip()

            user_input = input()

            try:
                variables[var_name] = int(user_input)

            except:
                variables[var_name] = user_input


        # ============================================
        # IF
        # ============================================

        elif line.startswith("dope shope"):

            condition = line.replace("dope shope", "")
            condition = condition.replace(":", "").strip()

            result = eval(condition, {}, variables)

            i += 1

            block = []

            while i < len(code):

                next_line = code[i]

                if next_line.strip() == "yo yo honey singh":
                    break

                block.append(next_line)

                i += 1

            if result:
                execute(block)


        # ============================================
        # LOOP
        # ============================================

        elif line.startswith("blue eyes"):

            loop = line.replace("blue eyes", "")
            loop = loop.replace(":", "").strip()

            parts = loop.split("in")

            var_name = parts[0].strip()
            iterable = parts[1].strip()

            iterable = eval(iterable, {}, variables)

            i += 1

            block = []

            while i < len(code):

                next_line = code[i]

                if next_line.strip() == "yo yo honey singh":
                    break

                block.append(next_line)

                i += 1

            for item in iterable:

                variables[var_name] = item

                execute(block)


        # ============================================
        # UNKNOWN COMMAND
        # ============================================

        else:

            print("YO BRO UNKNOWN COMMAND:", line)


        i += 1



# ============================================
# FILE EXECUTION
# ============================================

filename = sys.argv[1]

with open(filename, "r") as file:

    code = file.readlines()

execute(code)

