import re
from storage import all_people, find_by_cpf, save_person, update_person, delete_person

CPF_RE = re.compile(r"^\d{11}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
CEL_RE = re.compile(r"^\d{10,11}$")

def validate(person: dict):
    if not CPF_RE.match(person.get('cpf', '')):
        raise ValueError('CPF inválido — deve conter 11 dígitos numéricos')
    if not person.get('nome'):
        raise ValueError('Nome obrigatório')
    if not EMAIL_RE.match(person.get('email', '')):
        raise ValueError('Email inválido')
    if not CEL_RE.match(person.get('celular', '')):
        raise ValueError('Celular inválido — 10 ou 11 dígitos')

def list_people():
    return all_people()

def get_person(cpf):
    p = find_by_cpf(cpf)
    if not p:
        raise KeyError('Não encontrado')
    return p

def create_person(person):
    validate(person)
    save_person(person)
    return person

def edit_person(cpf, person):
    validate(person)
    update_person(cpf, person)
    return person

def remove_person(cpf):
    delete_person(cpf)
