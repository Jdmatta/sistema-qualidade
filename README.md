# Sistema de Controle de Producao e Qualidade

Prototipo em Python para controle de qualidade de pecas em uma linha de montagem industrial.

---

## Criterios de Qualidade

| Atributo     | Condicao de Aprovacao |
|--------------|-----------------------|
| Peso         | Entre 95g e 105g      |
| Cor          | Azul ou Verde         |
| Comprimento  | Entre 10cm e 20cm     |

---

## Como Rodar

### Pre-requisitos
- Python 3.8 ou superior
- Nenhuma biblioteca externa necessaria

### Passo a Passo

**1. Clone ou baixe o repositorio:**
```bash
git clone https://github.com/seu-usuario/sistema-qualidade.git
cd sistema-qualidade
```

**2. Execute o programa:**
```bash
python sistema_qualidade.py
```

**3. Navegue pelo menu:**
```
========================================
  SISTEMA DE QUALIDADE
  Linha de Montagem Industrial
========================================
  1. Cadastrar nova peca
  2. Listar pecas aprovadas/reprovadas
  3. Remover peca cadastrada
  4. Listar caixas fechadas
  5. Gerar relatorio final
  0. Sair
========================================
```

---

## Exemplos de Entrada e Saida

### Peca APROVADA
```
  ID da peca: P001
  Peso (g): 100
  Cor: azul
  Comprimento (cm): 15

  [APROVADA] Peca 'P001' adicionada a caixa atual (1/10).
```

### Peca REPROVADA
```
  ID da peca: P002
  Peso (g): 80
  Cor: vermelho
  Comprimento (cm): 25

  [REPROVADA] Peca 'P002' nao passou na avaliacao:
    - Peso fora do padrao (80g | esperado: 95g a 105g)
    - Cor invalida ('vermelho' | aceitas: azul ou verde)
    - Comprimento fora do padrao (25cm | esperado: 10cm a 20cm)
```

### Fechamento automatico de caixa
```
  [APROVADA] Peca 'P010' adicionada a caixa atual (10/10).
  [CAIXA 1 FECHADA] 10 pecas embaladas!
```

### Relatorio Final
```
==================================================
       RELATORIO FINAL DE PRODUCAO
==================================================
  Total de pecas cadastradas : 12
  Total de pecas aprovadas   : 10
  Total de pecas reprovadas  : 2
  Caixas fechadas            : 1
  Pecas na caixa atual       : 0/10
  Taxa de aprovacao          : 83.3%

  -- MOTIVOS DE REPROVACAO --
    - Peso fora do padrao: 1 peca(s)
    - Cor invalida: 2 peca(s)
==================================================
```

---

## Estrutura do Projeto

```
sistema-qualidade/
│
├── sistema_qualidade.py   # Codigo fonte principal
└── README.md              # Este arquivo
```

---

## Logica do Sistema

- **Funcoes**: cada opcao do menu e uma funcao independente
- **Condicoes** (if/else): aplicam os criterios de qualidade em cada peca
- **Repeticao** (while): mantem o menu ativo ate o usuario sair
- **Listas**: armazenam as pecas e as caixas
- **Dicionarios**: guardam os dados de cada peca (id, peso, cor, comprimento, status, motivos)

---

## Expansoes Futuras

- Integracao com sensores IoT (balanca, laser, camera)
- Banco de dados para salvar o historico de producao
- Dashboard web para acompanhar em tempo real
- IA para detectar defeitos visuais nas pecas
