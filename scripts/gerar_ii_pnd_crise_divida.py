#!/usr/bin/env python3
"""Gera deck Anki — Economia: O II PND e a Crise da Dívida Externa (1974-1984).

Itens do edital: 4.7 Desaceleração e II PND; 4.8 Crise dos anos 1980 (parcial).
Fonte: Anotações — O II PND e a Crise da Dívida Externa (sem material do professor).
"""
import genanki, random, os

DECK_DIR = "/Users/marantes.isabela/Desktop/cacd-learning/anki/decks/economia"
os.makedirs(DECK_DIR, exist_ok=True)


def make_deck(deck_title, file_name, cards):
    model = genanki.Model(
        random.randrange(1 << 30, 1 << 31), "CACD Direito Rodadas",
        fields=[{"name": "Frente"}, {"name": "Verso"}],
        templates=[{"name": "Card", "qfmt": "{{Frente}}",
                    "afmt": "{{FrontSide}}<hr id=answer>{{Verso}}"}])
    deck = genanki.Deck(random.randrange(1 << 30, 1 << 31), deck_title)
    for f, v in cards:
        deck.add_note(genanki.Note(model=model, fields=[f, v]))
    genanki.Package(deck).write_to_file(f"{DECK_DIR}/{file_name}")
    print(f"✅ {file_name} — {len(cards)} cards")


F = "[Anotações da aula]"
CARDS = [
    ('Diante do primeiro choque do petróleo, o governo Geisel entendeu que a crise seria passageira e optou pelo ajustamento, contraindo a demanda e desvalorizando o câmbio antes de lançar o II PND.',
     f'<b>ERRADO.</b> Geisel optou pelo <b>financiamento</b>: ajuste estrutural, pelo lado da oferta, mantendo o crescimento com empréstimos externos baratos (petrodólares). O <b>ajustamento</b>, que supunha crise temporária, recomendava justamente contenção de demanda e desvalorização. Pesou a distensão política: uma recessão aumentaria a pressão sobre o regime. {F}'),
    ('No debate entre ajustar e financiar, a Fazenda, com Mário Henrique Simonsen, inclinava-se ao ajustamento, enquanto o Planejamento, com Reis Veloso, defendia o financiamento e formulou o II PND.',
     f'<b>CERTO.</b> Simonsen era mais favorável ao ajustamento, embora tenha apoiado o plano; Reis Veloso foi seu defensor e criador. A banca costuma inverter as pastas ou atribuir o plano a Delfim Netto. {F}'),
    ('O II PND diagnosticava vulnerabilidade externa ligada a uma estrutura produtiva incompleta e priorizou os bens de consumo duráveis para sustentar o crescimento acelerado.',
     f'<b>ERRADO.</b> O diagnóstico está certo, mas os alvos foram <b>bens de capital, insumos básicos e infraestrutura</b>, para completar a matriz industrial. Os duráveis haviam liderado o milagre; no período do II PND, os bens de produção cresceram mais que eles. {F}'),
    ('O financiamento do II PND apoiou-se no investimento de estatais, que se endividavam diretamente no exterior, e em crédito do BNDES ao setor privado a juros reais negativos.',
     f'<b>CERTO.</b> O Estado respondia por parcela muito grande do investimento, e as estatais captavam fora pela Lei 4.131. O setor privado recebia crédito subsidiado do BNDES, reforçado por recursos do PIS/PASEP. Daí o esgotamento posterior da capacidade financeira do Estado. {F}'),
    ('Os mecanismos da Carta Circular 230 e da Resolução 432 funcionavam como proteção cambial ao setor privado, transferindo ao setor público o custo das desvalorizações.',
     f'<b>CERTO.</b> Empresas endividadas em dólar podiam fazer depósitos antecipados em moeda estrangeira, e o risco acabava no Banco Central, que atuava como um seguro. Com as maxidesvalorizações posteriores, isso engordou a dívida pública. {F}'),
    ('A interpretação da "marcha forçada", de Castro e Souza, considera o II PND uma estratégia equivocada, pois optou por crescer com dívida quando deveria ter ajustado a economia.',
     f'<b>ERRADO.</b> Castro e Souza <b>criticam</b> essa leitura: o plano completou a matriz industrial, reduziu a dependência de importações, diversificou exportações e gerou os superávits comerciais dos anos 80. O plano criou o problema (dívida), mas também a solução. {F}'),
    ('Embora bem-sucedido na transformação produtiva, o II PND não alcançou o objetivo distributivo, e a concentração de renda continuou a piorar.',
     f'<b>CERTO.</b> O plano pretendia opor-se à ideia de que o bolo deveria crescer antes de ser dividido, associada a Delfim Netto, mas fracassou nesse ponto. Seu objetivo de descentralização tratava sobretudo da concentração <b>espacial</b> da renda. {F}'),
    ('O choque dos juros promovido pelo Federal Reserve sob Paul Volcker refletia a ascensão de ideias que viam na política monetária o principal instrumento para sustentar o pleno emprego.',
     f'<b>ERRADO.</b> Com monetaristas e novos clássicos, a política monetária passou a ser vista como meio de <b>conter a inflação</b> e restabelecer o poder de compra do dólar, não de manter o pleno emprego. Para o Brasil endividado, a alta dos juros ampliou o serviço da dívida. {F}'),
    ('Em 1979, Delfim Netto atribuiu o desequilíbrio externo mais ao desajuste de preços relativos que ao excesso de demanda e promoveu uma maxidesvalorização, combinada a contração monetária e creditícia.',
     f'<b>CERTO.</b> Simonsen propusera ajuste recessivo, sem apoio político, e saiu. Delfim somou desvalorização, aperto monetário, alta de tarifas públicas, a criação da SEST e reajustes salariais semestrais, numa estratégia que se pretendia não recessiva. {F}'),
    ('A maxidesvalorização de 1979 produziu expressiva depreciação do câmbio real e reequilibrou o balanço de pagamentos, ajudada pela prefixação da correção monetária e cambial.',
     f'<b>ERRADO.</b> A inflação <b>corroeu</b> rapidamente a desvalorização, sem depreciação real. A prefixação abaixo da inflação foi tentativa malsucedida de dirigir expectativas, e a indexação alimentou a inércia inflacionária. Petróleo e juros pioraram as contas externas. {F}'),
    ('A partir de 1981, a política de ajuste buscou reduzir a absorção interna para gerar excedentes exportáveis, resultando em recessão e reversão do saldo comercial insuficiente para cobrir o serviço da dívida.',
     f'<b>CERTO.</b> Juros reais altos, controle das importações e incentivo às exportações produziram recessão. As transações correntes seguiram deficitárias, e a moratória mexicana cortou o financiamento, levando o país ao FMI e a nova rodada recessiva. {F}'),
    ('A melhora das contas externas a partir de 1983 decorreu principalmente de um forte salto das exportações, favorecido por política fiscal expansionista.',
     f'<b>ERRADO.</b> A chave foi o <b>controle das importações</b>; as exportações não cresceram tanto, e a política fiscal tornou-se <b>restritiva</b>. Só em 1984-85, com petróleo e juros em queda e a economia dos EUA em recuperação, houve saldo elevado e retomada. {F}'),
    ('A dívida externa era majoritariamente pública, mas as divisas das exportações eram geradas pelo setor privado, de modo que o governo recorreu ao endividamento interno para adquiri-las.',
     f'<b>CERTO.</b> Superávit fiscal era inviável (juros, recessão, incentivos e perda de receita) e emitir moeda chocava com o combate à inflação. Restou vender títulos, com juros cada vez mais altos e prazos curtos, transformando dívida externa em interna. {F}'),
    ('Pelo efeito Oliveira-Tanzi, tal como aplicado ao período, a aceleração inflacionária reduzia o déficit público, pois as receitas eram mais indexadas que as despesas.',
     f'<b>ERRADO.</b> A aceleração da inflação <b>elevava</b> o déficit: as <b>despesas</b> eram mais indexadas, corrigidas automaticamente, enquanto a arrecadação perdia valor real. A recessão ainda reduzia a base de tributação. {F}'),
    ('Ao fim do governo Figueiredo, o país combinava recuperação econômica e superávit comercial recorde com dívida interna em forte alta e inflação muito elevada.',
     f'<b>CERTO.</b> Os salários recuperavam-se com reajustes mais curtos, mas o pagamento de juros mantinha altos os déficits operacional e nominal, apesar da contração fiscal. Atenção: o resultado <b>primário</b> exclui os juros; o nominal os inclui. {F}'),
]

if __name__ == "__main__":
    make_deck("REVIEW::Economia::O II PND e a Crise da Dívida Externa (1974-1984)",
              "Economia - O II PND e a Crise da Dívida Externa (1974-1984).apkg", CARDS)
