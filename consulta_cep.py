import requests
import mysql.connector

cep = input("Digite o CEP: ")

url = f"https://viacep.com.br/ws/{cep}/json/"
response = requests.get(url)
dados = response.json()

if "erro" in dados:
    print("CEP não encontrado!")
else:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="3010",
        database="cep"
    )

    cursor = con.cursor()

    sql = """
    INSERT INTO enderecos (cep, logradouro, bairro, cidade, estado)
    VALUES (%s, %s, %s, %s, %s)
    """

    valores = (
        dados["cep"],
        dados["logradouro"],
        dados["bairro"],
        dados["localidade"],
        dados["uf"]
    )

    cursor.execute(sql, valores)
    con.commit()

    print("CEP salvo com sucesso!")
    print("CEP:", dados["cep"])
    print("Logradouro:", dados["logradouro"])
    print("Bairro:", dados["bairro"])
    print("Cidade:", dados["localidade"])
    print("Estado:", dados["uf"])

    cursor.close()
    con.close()