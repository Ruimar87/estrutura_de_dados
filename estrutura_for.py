# É usado para iterar sobre alementos de uma sequência, ou para repetir blocos determinada vezes.

#Exiba todos os produtos que estão na lista. Exiba com a seguinte estrutura:
#Temos disponível o {produto}.

lista = ["Smartphone", "SmartTV", "Geladeira", "Videogame", "Fogão", "Relógio", "Notebook"]
print("🛒 Produtos disponíveis em estoque: ")

for produto in lista:
    print(f"Temos disponível o/a{produto}")