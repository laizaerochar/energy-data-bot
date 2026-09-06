# Energy Data Bot — Automação de Relatórios de Geração e Custo

## Sobre o Projeto
Este projeto foi pensado para demonstrar como fluxos de automação podem ser construídos em Python puro, simulando o tipo de lógica normalmente implementada em ferramentas visuais de RPA como Automation Anywhere, representando assim meu processo de aprendizado em **RPA (Automação de Processos Robóticos) com Python**. Queria ir além dos tutoriais e construir algo mais próximo de um caso real — então simulei um problema comum em operação de microrredes de energia, nesse cenário: um operador recebe diariamente arquivos CSV e Excel de diferentes fontes (geração solar, consumo, custos). Hoje ele faz isso manualmente — abre arquivo por arquivo, copia dados, calcula métricas. Esse bot automatiza esse fluxo completo.

## O que eu aprendi

- Organizar um projeto Python em módulos com responsabilidades separadas
- Processar dados com **Pandas**, incluindo lógica de autoconsumo e excedente solar
- Gerar relatórios **PDF com gráficos** usando `fpdf2` e `matplotlib`
- Implementar **logging profissional** — essencial em RPA para rastrear erros sem travar o robô

## Como funciona

```
data/input/   →   Extractor   →   Processor   →   Reporter   →   reports/
(CSV/XLSX)       (lê e valida)   (calcula)       (PDF + gráfico)
```

## Exemplo de Entrada

Coloque arquivos `.csv` ou `.xlsx` na pasta `data/input/` com as seguintes colunas:

| tempo | geracao | consumo |
|-------|---------|---------|
| 08:00 | 1.2     | 2.0     |
| 10:00 | 4.8     | 3.0     |
| 12:00 | 7.5     | 4.0     |

## Como rodar

```bash
pip install -r requirements.txt
python main.py
```
## mais informações sobre o projeto
laizaerocha@gmail.com 