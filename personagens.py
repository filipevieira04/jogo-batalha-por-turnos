class Personagem:
    def __init__(self, vida, energia, defesa, nome_ataque, ataque, nome):
        self.nome_ataque = nome_ataque
        self.energia = energia          # essa energia começa em 0
        self.ataque = ataque
        self.vida = vida
        self.nome = nome
        self.defesa = defesa

    def atacando(self, ataque, outro_personagem):
        # usa max(0, ...) para o ataque nunca "curar" o alvo
        # quando a defesa é maior que o ataque
        dano_causado = max(0, ataque - outro_personagem.defesa)
        outro_personagem.vida -= dano_causado
        return dano_causado

    def esta_vivo(self):
        return self.vida > 0

    def recarregar_energia(self, quantidade=5):
        # implementa a regra "+5 de energia conforme o passar dos turnos"
        if self.esta_vivo():
            self.energia += quantidade


class Especial(Personagem):
    def __init__(self, vida, energia, defesa, nome_ataque, ataque, nome,
                 nome_especial, ataque_especial, energia_especial, alvos_especial):
        super().__init__(vida, energia, defesa, nome_ataque, ataque, nome)
        self.nome_especial = nome_especial
        self.ataque_especial = ataque_especial
        self.energia_especial = energia_especial
        self.alvos_especial = alvos_especial

    def pode_usar_especial(self):
        return self.energia >= self.energia_especial

    def usando_especial(self, lista_alvos):
        if not self.pode_usar_especial():
            print("O personagem não possui energia suficiente!")
            return []

        resultados = []
        for alvo in lista_alvos[:self.alvos_especial]:
            dano_causado = max(0, self.ataque_especial - alvo.defesa)
            alvo.vida -= dano_causado
            resultados.append((alvo.nome, dano_causado))

        self.energia = 0
        return resultados


class Mago(Especial):
    def __init__(self, nome):
        super().__init__(30, 0, 3, "bola de fogo", 10, nome, "chuva de meteoritos", 8, 20, 3)


class Ogro(Especial):
    def __init__(self, nome):
        super().__init__(50, 0, 5, "soco atordoador", 10, nome, "faz o urro", 10, 25, 3)


class Dragao(Especial):
    def __init__(self, nome):
        super().__init__(70, 0, 2, "cauda chicote", 12, nome, "cuspe elétrico", 15, 30, 3)


class Arqueiro(Especial):
    def __init__(self, nome):
        super().__init__(20, 0, 3, "flecha precisa", 8, nome, "ataque explosivo", 15, 15, 2)


class Cavaleiro(Especial):
    def __init__(self, nome):
        super().__init__(40, 0, 5, "esgrima tradicional", 8, nome, "espada mágica", 30, 25, 1)
