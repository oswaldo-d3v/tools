import gen_crts
import os

data_ca = {
    "C" : "SV",
    "ST" : "San Salvador",
    "L" : "Guazapa",
    "O" : "Home Lab CA",
    "OU" : "IT",
    "CN" : "ns.home.lab",
    "emailAddress" : "mescobar@mail.com"
}

directorio = os.getcwd()
f_ca = f"{directorio}/HomeLabCA.pem"
f_ca_key = f"{directorio}/HomeLabCA.key"
pass_ca = "toor"
days = 3650

gen_crts.gen_ca(f_ca_key, pass_ca, f_ca, days, data_ca)

directorio_certs = f"{directorio}/certs"

if not os.path.exists(directorio_certs):
    os.mkdir(directorio_certs)
    print(f"Create {directorio_certs}... OK")
else:
    print(f"{directorio_certs}... OK")

servicios = ["proxmox", "portainer", "npm", "passbolt", "calibre", "outline", "transmission", "authentik", "volumio"]

for servicio in servicios:
    f_key = f"{directorio_certs}/{servicio}.key"
    f_csr = f"{directorio_certs}/{servicio}.csr"
    f_crt = f"{directorio_certs}/{servicio}.crt"
    f_text = f"{directorio_certs}/{servicio}.text"

    content_text = f'''authorityKeyIdentifier=keyid,issuer
basicConstraints=CA:FALSE
keyUsage = digitalSignature, nonRepudiation, keyEncipherment, dataEncipherment
subjectAltName = @alt_names

[alt_names]
DNS.1 = {servicio}.home.lab'''

    data_crt = {
        "C" : "SV",
        "ST" : "San Salvador",
        "L" : "Guazapa",
        "O" : "Home Lab",
        "OU" : "IT",
        "CN" : f"{servicio}.home.lab",
        "emailAddress" : "mescobar@mail.com"
    }

    gen_crts.gen_crt(f_csr, f_key, data_crt, f_text, content_text, f_crt, f_ca, f_ca_key, pass_ca, 1830)
    pass

