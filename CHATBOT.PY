from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

usuarios = {}

# ===== MENUS =====

def menu_principal():
    return """Olá! Em que posso ajudar? 🤖

1 - Manual do aluno
2 - Dúvidas sobre faltas, saídas e atrasos
3 - Informações gerais
4 - Local de aula
5 - Localizar professor
6 - Atestado médico

Digite o número da opção.
"""

def menu_faltas():
    return """Dúvidas sobre faltas, saídas e atrasos

1 - Compensação de ausência
2 - Saída antecipada
3 - Limite de faltas
4 - Atrasos
5 - Voltar
"""

def menu_info():
    return """Informações gerais

1 - Informações sobre estágio
2 - Horário da biblioteca
3 - Contato da secretaria
4 - Calendário
5 - Voltar
"""

def menu_atestado():
    return """Atestado médico

1 - Informações sobre atestados
2 - Onde entregar e prazo
3 - Documentos aceitos
4 - Dúvidas sobre CID
5 - Voltar
"""

# ===== WHATSAPP =====

@app.route("/whatsapp", methods=["POST"])
def whatsapp():

    numero = request.form.get("From")
    mensagem = request.form.get("Body").strip()

    if numero not in usuarios:
        usuarios[numero] = "menu"

    estado = usuarios[numero]

    # ===== MENU FALTAS =====

    if estado == "faltas":

        if mensagem == "1":
            resposta = "Compensação de ausência será analisada conforme a proposta pedagógica.\n\n" + menu_faltas()

        elif mensagem == "2":
            resposta = """Saída antecipada

Maiores de idade: autorização do docente no portal.
Menores: responsável deve buscar o aluno.

Enviar autorização com:
- Nome do responsável
- Grau de parentesco
- Nome do aluno
- Turma
- Data e horário\n\n""" + menu_faltas()

        elif mensagem == "3":
            resposta = "O aluno deve ter frequência mínima de 75%.\n\n" + menu_faltas()

        elif mensagem == "4":
            resposta = "Atrasos permitidos: até 15 minutos, até 3 vezes por semestre.\n\n" + menu_faltas()

        elif mensagem == "5":
            usuarios[numero] = "menu"
            resposta = menu_principal()

        else:
            resposta = "Opção inválida.\n\n" + menu_faltas()

    # ===== MENU INFORMAÇÕES =====

    elif estado == "info":

        if mensagem == "1":
            resposta = "Para oportunidades de estágio, procurar Alex.\n\n" + menu_info()

        elif mensagem == "2":
            resposta = """Horário da biblioteca

Segunda a sexta:
08h às 19h15
20h15 às 22h

Sábado:
08h às 13h15\n\n""" + menu_info()

        elif mensagem == "3":
            resposta = "Contato da secretaria: [colocar contato]\n\n" + menu_info()

        elif mensagem == "4":
            resposta = "Calendário disponível no portal educacional.\n\n" + menu_info()

        elif mensagem == "5":
            usuarios[numero] = "menu"
            resposta = menu_principal()

        else:
            resposta = "Opção inválida.\n\n" + menu_info()

    # ===== MENU ATESTADO =====

    elif estado == "atestado":

        if mensagem == "1":
            resposta = "Informações sobre atestados médicos.\n\n" + menu_atestado()

        elif mensagem == "2":
            resposta = "O atestado deve ser enviado em até 72 horas pelo formulário.\n\n" + menu_atestado()

        elif mensagem == "3":
            resposta = """Documentos aceitos

- Afastamento médico
- Serviço militar
- Declaração de óbito
- Provão paulista
- Atestado de acompanhante
- Licença maternidade/paternidade\n\n""" + menu_atestado()

        elif mensagem == "4":
            resposta = "CID significa Classificação Internacional de Doenças.\n\n" + menu_atestado()

        elif mensagem == "5":
            usuarios[numero] = "menu"
            resposta = menu_principal()

        else:
            resposta = "Opção inválida.\n\n" + menu_atestado()

    # ===== MENU PRINCIPAL =====

    else:

        if mensagem.lower() in ["menu", "0", "voltar"]:
            usuarios[numero] = "menu"
            resposta = menu_principal()

        elif mensagem == "1":
            resposta = "Manual do aluno disponível no portal educacional.\n\n" + menu_principal()

        elif mensagem == "2":
            usuarios[numero] = "faltas"
            resposta = menu_faltas()

        elif mensagem == "3":
            usuarios[numero] = "info"
            resposta = menu_info()

        elif mensagem == "4":
            resposta = "Para saber o local da aula consulte o portal educacional.\n\n" + menu_principal()

        elif mensagem == "5":
            resposta = "Para localizar um professor consulte a secretaria.\n\n" + menu_principal()

        elif mensagem == "6":
            usuarios[numero] = "atestado"
            resposta = menu_atestado()

        else:
            resposta = menu_principal()

    resp = MessagingResponse()
    resp.message(resposta)

    return str(resp)


if __name__ == "__main__":
    app.run(port=5000)
