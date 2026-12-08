"""Resumo descritivo das avaliações por API e tipo de execução.

Exportar as três abas de avaliação da planilha para CSV UTF-8.
Uso: python consolidar_avaliacao.py resumo.csv OpenAI.csv Anthropic.csv Gemini.csv
Somente avaliações completas são contabilizadas. Campos ausentes não são zero.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

ORDINAIS = ('Correção factual', 'Completude', 'Precisão', 'Consistência',
            'Clareza', 'Profundidade', 'Fidelidade / evidência documental')
BINARIOS = ('Omissão', 'Alucinação', 'Erro')


def consolidar(arquivos):
    grupos = defaultdict(list)
    identificadores = set()
    for arquivo in arquivos:
        api = Path(arquivo).stem
        with open(arquivo, encoding='utf-8-sig', newline='') as f:
            amostra = f.read(8192)
            f.seek(0)
            leitor = csv.DictReader(f, dialect=csv.Sniffer().sniff(amostra, delimiters=';,\t'))
            obrigatorios = {'ID slot', 'Tipo execução', 'Situação avaliação', *ORDINAIS, *BINARIOS}
            if not obrigatorios.issubset(leitor.fieldnames or []):
                raise ValueError(f'Colunas obrigatórias ausentes: {arquivo}')
            for linha in leitor:
                if linha['Situação avaliação'].strip() != 'Concluída':
                    continue
                slot = linha['ID slot'].strip()
                if not slot or (api, slot) in identificadores:
                    raise ValueError(f'Identificador ausente ou duplicado: {api}/{slot}')
                identificadores.add((api, slot))
                notas = {k: int(linha[k]) for k in ORDINAIS + BINARIOS}
                if any(notas[k] not in (0, 1, 2) for k in ORDINAIS) or any(notas[k] not in (0, 1) for k in BINARIOS):
                    raise ValueError(f'Nota fora da escala: {api}/{slot}')
                notas['Acerto documental completo'] = int(all(notas[k] == 2 for k in (ORDINAIS[0], ORDINAIS[1], ORDINAIS[6])))
                grupos[(api, linha['Tipo execução'])].append(notas)
    return grupos


def salvar(destino, grupos):
    campos = ['API', 'Tipo execução', 'N avaliações', *ORDINAIS, *BINARIOS, 'Acerto documental completo']
    with open(destino, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, campos, delimiter=';')
        w.writeheader()
        for (api, tipo), linhas in sorted(grupos.items()):
            w.writerow({'API': api, 'Tipo execução': tipo, 'N avaliações': len(linhas),
                        **{k: sum(x[k] for x in linhas) / len(linhas) for k in campos[3:]}})


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit('Uso: python consolidar_avaliacao.py resumo.csv OpenAI.csv Anthropic.csv Gemini.csv')
    salvar(sys.argv[1], consolidar(sys.argv[2:]))
