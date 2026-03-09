import string
import random
print("Bem-vindo(a) ao Verificador de Força de Senha!")
# Detector de Força de Senha


def verificar_forca_senha(senha):
    if len(senha) < 6:
        return "Fraca"
    elif len(senha) < 10:
        return "Média"
    elif len(senha) < 14:
        return "Forte"
    else:
        return "Muito Forte"


senha_usuario = input("Digite sua senha: ")
forca = verificar_forca_senha(senha_usuario)
print(f"A força da sua senha é: {forca}\n")
# detector de senha comum
senhas_comuns = [
    "123456", "password", "123456789", "12345", "12345678",
    "qwerty", "abc123", "football", "monkey", "letmein",
    "111111", "1234", "1234567", "dragon", "baseball",
    "sunshine", "iloveyou", "trustno1", "princess", "adobe123", "123123", "welcome", "login", "admin", "solo",
    "1q2w3e4r", "master", "666666", "photoshop", "1qaz2wsx", "qwertyuiop", "ashley", "mustang", "121212",
    "starwars", "654321", "bailey", "access", "flower", "555555", "passw0rd", "shadow", "lovely",
    "7777777", "michael", "football1", "jesus", "ninja", "mustang1", "password1", "123qwe", "killer", "trustno1", "jordan", "jennifer", "zxcvbnm", "asdfghjkl", "qwerty123", "1q2w3e4r5t", "1234567890", "123456789a", "123456789b", "123456789c", "123456789d", "123456789e", "123456789f", "123456789g", "123456789h", "123456789i", "123456789j", "123456789k", "123456789l", "123456789m", "123456789n", "123456789o", "123456789p", "123456789q", "123456789r", "123456789s", "123456789t", "123456789u", "123456789v", "123456789w", "123456789x", "123456789y", "123456789z"]
if senha_usuario in senhas_comuns:
    print("⚠ Atenção: Sua senha é muito comum e fácil de adivinhar! Considere escolher uma senha mais forte.\n")

# analise de senha
print("Analisando sua senha...")
print("Minúsculas: " + ("✔ Sim" if any(c.islower()
      for c in senha_usuario) else "✘ Não"))
print("Maiúsculas: " + ("✔ Sim" if any(c.isupper()
      for c in senha_usuario) else "✘ Não"))
print("Números: " + ("✔ Sim" if any(c.isdigit()
      for c in senha_usuario) else "✘ Não"))
print("Caracteres Especiais: " +
      ("✔ Sim" if any(c in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/" for c in senha_usuario) else "✘ Não"))

# pontuação da sua senha
pontuacao = 0
if len(senha_usuario) >= 6:
    pontuacao += 1
if len(senha_usuario) >= 10:
    pontuacao += 1
if len(senha_usuario) >= 14:
    pontuacao += 1
if any(c.islower() for c in senha_usuario):
    pontuacao += 1
if any(c.isupper() for c in senha_usuario):
    pontuacao += 1
if any(c.isdigit() for c in senha_usuario):
    pontuacao += 1
if any(c in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/" for c in senha_usuario):
    pontuacao += 1
if len(set(senha_usuario)) > 5:
    pontuacao += 1
if len(set(senha_usuario)) > 10:
    pontuacao += 1
if len(set(senha_usuario)) > 15:
    pontuacao += 1
# barra de força da senha


def barra_forca(pontuacao):
    total_barras = 10
    barras_preenchidas = int((pontuacao / total_barras) * total_barras)
    barra = "[" + "██" * barras_preenchidas + "-" * \
        (total_barras - barras_preenchidas) + "]"
    return barra


barra = barra_forca(pontuacao)
print(f"Barra de força da senha: {barra} {pontuacao}/10")

# Dicas para melhorar a senha
if forca == "Fraca" or forca == "Média" or forca == "Forte":
    print("Dicas para melhorar sua senha:")
    print("- Use uma combinação de letras maiúsculas e minúsculas.")
    print("- Use 14 ou mais caracteres para uma senha mais forte.")
    print("- Inclua números e caracteres especiais.")
    print("- Evite usar palavras comuns ou informações pessoais.")
    print("- Considere usar um gerenciador de senhas para criar senhas fortes e únicas.")

# probalidade de quebra da senha


def calcular_probabilidade_quebra(senha):
    caracteres_unicos = len(set(senha))
    comprimento = len(senha)

    combinacoes_possiveis = caracteres_unicos ** comprimento
    probabilidade_quebra = 1 / combinacoes_possiveis

    return probabilidade_quebra, combinacoes_possiveis


probabilidade, combinacoes_possiveis = calcular_probabilidade_quebra(
    senha_usuario)

tentativas_por_segundo = 1_000_000_000
tempo_para_quebra = combinacoes_possiveis / tentativas_por_segundo

print(f"\nA probabilidade de quebra da sua senha é: {probabilidade:.10f}")

print("Tempo estimado para quebra da senha:")

if tempo_para_quebra < 60:
    print("Menos de 1 minuto")
elif tempo_para_quebra < 3600:
    print("Alguns minutos")
elif tempo_para_quebra < 86400:
    print("Algumas horas")
elif tempo_para_quebra < 31536000:
    print("Alguns dias")
elif tempo_para_quebra < 31536000000:
    print("Alguns anos")
else:
    print("Bilhões de anos")

# gerador de senha forte (caso o usuario queira)


def gerar_senha_forte(tamanho=16):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha


try:
    resposta = input("\nDeseja gerar uma senha forte? (s/n): ")
    if resposta.lower() == 's':
        nova_senha = gerar_senha_forte()
        print(f"Sua nova senha forte é: {nova_senha}")
    else:
        print("Obrigado por usar o Verificador de Força de Senha!")
except Exception as e:
    print(f"Ocorreu um erro: {e}")
