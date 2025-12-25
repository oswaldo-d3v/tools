def get_cmd_genkey(file: str, enable_pass: bool = False, password: str = "") -> list:
    if enable_pass:
        return f"openssl genrsa -des3 -out {file} 2048 -passout pass:{password}".split()
    else:
        return f"openssl genrsa -out {file} 2048".split()
    
def _gen_subj(subj: dict) -> str:
    return f'/C={subj.get("C")}/ST={subj.get("ST")}/L={subj.get("L")}/O={subj.get("O")}/OU={subj.get("OU")}/CN={subj.get("CN")}/emailAddress={subj.get("emailAddress")}'
    
def get_cmd_genca(file: str, key: str, password: str, days: int, subj: dict) -> list:
    cmd_genca = f"openssl req -x509 -new -key {key} -passin pass:{password} -sha256 -days {days} -out {file} -subj".split()
    cmd_genca.append(_gen_subj(subj))
    return cmd_genca

def get_cmd_gencsr(file: str, key: str, subj: dict) -> list:
    cmd_gencsr = f"openssl req -new -key {key} -out {file} -subj".split()
    cmd_gencsr.append(_gen_subj(subj))
    return cmd_gencsr

def get_cmd_gencrt(f_csr: str, f_ca: str, f_ca_key: str, pass_ca: str, f_crt: str, days: int, f_text: str) -> list:
    return f"openssl x509 -req -in {f_csr} -CA {f_ca} -CAkey {f_ca_key} -passin pass:{pass_ca} -CAcreateserial -out {f_crt} -days {days} -sha256 -extfile {f_text}".split()