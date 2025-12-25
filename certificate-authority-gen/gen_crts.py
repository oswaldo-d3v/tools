import os
import subprocess
import gen_cmds

def _execute(cmd: list, file: str):
    if not os.path.exists(file):
        subprocess.run(cmd, capture_output=True)
        print(f"Create {file}... OK")
        pass
    else:
        print(f"{file}... OK")
        pass
    pass

def gen_ca(f_key: str, password, f_ca: str, days: int, subj: dict):
    cmd_genkey = gen_cmds.get_cmd_genkey(f_key, True, password)
    _execute(cmd_genkey, f_key)
    cmd_genca = gen_cmds.get_cmd_genca(f_ca, f_key, password, days, subj)
    _execute(cmd_genca, f_ca)
    pass

def _gen_text(file: str, content: str):
    try:
        with open(file, "x") as file:
            file.write(content)
            print(f"Create {file}... OK")
            pass
    except FileExistsError:
        print(f"{file}... OK")
    pass

def gen_crt(f_csr, f_key, subj, f_text, text_content, f_crt, f_ca, f_ca_key, pass_ca, days):
    cmd_genkey = gen_cmds.get_cmd_genkey(f_key)
    _execute(cmd_genkey, f_key)
    cmd_gencsr = gen_cmds.get_cmd_gencsr(f_csr, f_key, subj)
    _execute(cmd_gencsr, f_csr)
    _gen_text(f_text, text_content)
    cmd_gencrt = gen_cmds.get_cmd_gencrt(f_csr, f_ca, f_ca_key, pass_ca, f_crt, days, f_text)
    _execute(cmd_gencrt, f_crt)
    pass 