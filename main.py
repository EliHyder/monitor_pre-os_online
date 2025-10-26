import requests
import smtplib



def get_product(id: int):
    response = requests.get(f'https://fakestoreapi.com/products/{id}')
    return response.json()

def send_email(mensagem: str):
    smt = smtplib.SMTP("smtp.gmail.com", 587)
    smt.starttls()
    smt.login("elihydy@gmail.com", "fsko tmhm leak yaxb")
    remetente = "elihydy@gmail.com"
    destinatario = "00001118269664sp@al.educacao.sp.gov.br"
    sms = f'''
    Subject: Relatorio de produtos

    {mensagem}
'''
    smt.sendmail(remetente, destinatario, sms)
    smt.quit()

ids = [1, 10, 5]

for r in ids:
    dado = get_product(r)
    print(dado["price"])
    if dado["price"] < 100:
        send_email(f"produto {dado["title"]}, id{dado["id"]} esta com preço abaixo de 100")

