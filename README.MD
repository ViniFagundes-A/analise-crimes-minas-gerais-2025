# 📊 Análise de Crimes Violentos em Minas Gerais – 2025

## 📌 Contexto
Este projeto apresenta uma análise exploratória de dados sobre crimes violentos ocorridos no estado de Minas Gerais no ano de 2025, utilizando dados públicos disponibilizados pelo Governo de Minas Gerais.  
Os dados disponíveis compreendem o período de **janeiro a setembro de 2025**, não contemplando o ano completo.

---

## 🎯 Objetivo do Projeto
O objetivo deste projeto é analisar e compreender o comportamento da criminalidade no estado de Minas Gerais, respondendo perguntas de negócio relacionadas à distribuição, frequência e perfil dos crimes registrados.

---

## ❓ Perguntas de Negócio Respondidas
- Quais tipos de crimes existem no dataset?
- Quantos registros existem no total?
- Os dados estão completos e confiáveis?
- Quais crimes tiveram mais e menos registros?
- Como os crimes se distribuem ao longo dos meses?
- Quais municípios concentram mais crimes?
- Como se comporta a Região Metropolitana de Belo Horizonte (RMBH) comparada ao interior?
- Quais padrões e limitações podem ser observados?

---

## 🧠 Metodologia
A análise foi realizada utilizando **Python e Pandas**, passando pelas seguintes etapas:
- Carregamento e inspeção dos dados
- Verificação de consistência e completude
- Análise exploratória por tipo de crime, município e período
- Comparação entre RMBH e interior, considerando valores absolutos e proporcionais
- Interpretação dos resultados com foco em insights de negócio

---

## 📊 Principais Insights
- O dataset contém **13 categorias diferentes de crimes violentos**.
- O crime com maior número de registros foi **Roubo Consumado**, totalizando **10.293 ocorrências**.
- O crime com menor número de registros foi **Sequestro e Cárcere Privado Tentado**, com apenas **5 ocorrências**.
- O mês de **janeiro** apresentou o maior volume de registros no período analisado.
- **Belo Horizonte** foi o município com maior concentração de crimes no estado.
- O roubo consumado foi o crime mais frequente tanto na **RMBH** quanto no **interior**, representando cerca de **52%** dos registros em ambas as regiões.

---

## ⚠️ Limitações
- Os dados analisados não abrangem o ano completo de 2025.
- Não foram considerados dados populacionais, impossibilitando o cálculo de taxas por 100 mil habitantes.
- A análise depende da qualidade e padronização dos dados públicos fornecidos.

---

## 🛠️ Tecnologias Utilizadas
- Python
- Pandas
- Git & GitHub

---

## ▶️ Como Executar o Projeto
1. Clone o repositório:
```bash
git clone https://github.com/ViniFagundes-A/analise-crimes-minas-gerais-2025.git
