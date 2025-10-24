import json
from typing import List, Optional

FILE = 'pessoas.txt'

def _read_lines() -> List[dict]:
    try:
        with open(FILE, 'r', encoding='utf-8') as f:
            return [json.loads(l) for l in f if l.strip()]
    except FileNotFoundError:
        return []

def _write_lines(rows: List[dict]):
    with open(FILE, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

def all_people():
    return _read_lines()

def find_by_cpf(cpf: str) -> Optional[dict]:
    for p in _read_lines():
        if p.get('cpf') == cpf:
            return p
    return None

def save_person(person: dict):
    rows = _read_lines()
    if find_by_cpf(person['cpf']):
        raise ValueError('CPF já existe')
    rows.append(person)
    _write_lines(rows)

def update_person(cpf: str, new: dict):
    rows = _read_lines()
    for i, p in enumerate(rows):
        if p.get('cpf') == cpf:
            rows[i] = new
            _write_lines(rows)
            return
    raise KeyError('CPF não encontrado')

def delete_person(cpf: str):
    rows = [p for p in _read_lines() if p.get('cpf') != cpf]
    _write_lines(rows)
