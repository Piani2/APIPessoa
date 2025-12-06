"""
Script de teste para validar os endpoints da API
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"


def test_criar_pessoa():
    """Testa criação de pessoa"""
    print("\n1. Criando pessoa...")
    payload = {
        "nome": "João Silva",
        "idade": 30,
        "email": "joao@example.com"
    }
    response = requests.post(f"{BASE_URL}/pessoas", json=payload)
    print(f"Status: {response.status_code}")
    pessoa = response.json()
    print(f"Resposta: {json.dumps(pessoa, indent=2, ensure_ascii=False)}")
    return pessoa["id"]


def test_criar_endereco(pessoa_id):
    """Testa criação de endereço"""
    print(f"\n2. Criando endereço para pessoa {pessoa_id}...")
    payload = {
        "logradouro": "Rua das Flores",
        "numero": "123",
        "estado": "SP",
        "cidade": "São Paulo",
        "bairro": "Centro",
        "pessoa_id": pessoa_id
    }
    response = requests.post(f"{BASE_URL}/enderecos", json=payload)
    print(f"Status: {response.status_code}")
    endereco = response.json()
    print(f"Resposta: {json.dumps(endereco, indent=2, ensure_ascii=False)}")
    return endereco["id"]


def test_criar_segundo_endereco(pessoa_id):
    """Testa criação de segundo endereço"""
    print(f"\n3. Criando segundo endereço para pessoa {pessoa_id}...")
    payload = {
        "logradouro": "Av. Paulista",
        "numero": "1000",
        "estado": "SP",
        "cidade": "São Paulo",
        "bairro": "Bela Vista",
        "pessoa_id": pessoa_id
    }
    response = requests.post(f"{BASE_URL}/enderecos", json=payload)
    print(f"Status: {response.status_code}")
    endereco = response.json()
    print(f"Resposta: {json.dumps(endereco, indent=2, ensure_ascii=False)}")


def test_obter_pessoa(pessoa_id):
    """Testa obter pessoa com endereços"""
    print(f"\n4. Obtendo pessoa {pessoa_id} com endereços...")
    response = requests.get(f"{BASE_URL}/pessoas/{pessoa_id}")
    print(f"Status: {response.status_code}")
    pessoa = response.json()
    print(f"Resposta: {json.dumps(pessoa, indent=2, ensure_ascii=False)}")


def test_listar_pessoas():
    """Testa listar todas as pessoas"""
    print("\n5. Listando todas as pessoas...")
    response = requests.get(f"{BASE_URL}/pessoas")
    print(f"Status: {response.status_code}")
    pessoas = response.json()
    print(f"Resposta: {json.dumps(pessoas, indent=2, ensure_ascii=False)}")


def test_criar_pessoa_email_duplicado():
    """Testa validação de email duplicado"""
    print("\n6. Tentando criar pessoa com email duplicado...")
    payload = {
        "nome": "Maria Silva",
        "idade": 25,
        "email": "joao@example.com"  # Email já existe
    }
    response = requests.post(f"{BASE_URL}/pessoas", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")


def test_criar_endereco_pessoa_inexistente():
    """Testa validação de pessoa inexistente"""
    print("\n7. Tentando criar endereço para pessoa inexistente...")
    payload = {
        "logradouro": "Rua Teste",
        "numero": "999",
        "estado": "RJ",
        "cidade": "Rio de Janeiro",
        "bairro": "Copacabana",
        "pessoa_id": 9999  # ID que não existe
    }
    response = requests.post(f"{BASE_URL}/enderecos", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")


if __name__ == "__main__":
    print("=" * 60)
    print("TESTANDO API DE PESSOAS E ENDEREÇOS")
    print("=" * 60)
    
    try:
        # Teste de sucesso
        pessoa_id = test_criar_pessoa()
        endereco_id = test_criar_endereco(pessoa_id)
        test_criar_segundo_endereco(pessoa_id)
        test_obter_pessoa(pessoa_id)
        test_listar_pessoas()
        
        # Testes de validação
        test_criar_pessoa_email_duplicado()
        test_criar_endereco_pessoa_inexistente()
        
        print("\n" + "=" * 60)
        print("TODOS OS TESTES CONCLUÍDOS!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERRO: Não foi possível conectar à API.")
        print("Certifique-se de que o servidor está rodando:")
        print("  uvicorn main:app --reload")
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
