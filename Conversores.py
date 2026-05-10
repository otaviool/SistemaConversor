class ConversorDecimal:

    def converter(self, valor):
        n = int(valor)
        return {
            "Binário": bin(n)[2:],
            "Hexadecimal": hex(n)[2:].upper()
        }

class ConversorBinario:

    def converter(self, valor):
        n = int(valor, 2)
        return {
            "Decimal": n,
            "Hexadecimal": hex(n)[2:].upper()
        }

class ConversorHexadecimal:

    def converter(self, valor):
        n = int(valor, 16)
        return {
            "Decimal": n,
            "Binário": bin(n)[2:],

        }
