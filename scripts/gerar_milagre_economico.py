#!/usr/bin/env python3
"""Gera deck Anki — Economia: O Milagre Econômico Brasileiro (1968-1973).

Itens do edital: 4.6 Retomada 1968–1973 (Milagre, I PND).
Fonte: Anotações — O Milagre Econômico Brasileiro (sem material do professor).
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
    ('O termo "milagre" associa-se ao aparente paradoxo de um crescimento muito acelerado acompanhado de queda da inflação e de superávit no balanço de pagamentos, liderado sobretudo pelos bens de consumo duráveis.',
     f'<b>CERTO.</b> Os setores líderes foram os duráveis (principalmente), os bens de capital em ritmo menor e a construção civil, com forte presença do Estado. O paradoxo está em contrariar o trade-off esperado entre crescimento e inflação e entre expansão da demanda e contas externas. A banca costuma trocar a liderança para os bens de capital. {F}'),
    ('Delfim Netto manteve o diagnóstico do PAEG de que a inflação decorria principalmente do excesso de demanda e, por isso, preservou políticas fiscal, monetária e creditícia contracionistas.',
     f'<b>ERRADO.</b> Houve <b>mudança de diagnóstico</b>: o PAEG já contraíra a demanda, e a inflação remanescente seria de <b>custos</b> (salários e encargos financeiros). Daí a guinada para políticas <b>expansionistas</b>, combinadas com controle salarial, tabelamento de juros e controle de preços. {F}'),
    ('Para conter a inflação de custos, o governo criou a Comissão Interministerial de Preços, que avaliava pedidos de reajuste, e o Banco Central passou a tabelar juros.',
     f'<b>CERTO.</b> A CIP sucedeu a CONEP, com composição parecida, e atuava ao lado da SUNAB (abastecimento). O tabelamento de juros atacava os encargos financeiros, e a política salarial anterior foi mantida. O erro típico é dizer que o milagre liberalizou preços e juros. {F}'),
    ('O regime de minidesvalorizações cambiais consistia em reajustes pequenos e frequentes, em datas previamente anunciadas, para valorizar o câmbio real e baratear importações.',
     f'<b>ERRADO.</b> As datas <b>não eram programadas</b>, e o objetivo era <b>evitar a apreciação do câmbio real</b>, preservando a competitividade das exportações. Seguia a paridade do poder de compra: desvalorizava-se conforme o diferencial entre a inflação brasileira e a dos EUA. Vigorou até o fim da década seguinte. {F}'),
    ('O Plano Estratégico de Desenvolvimento previa estabilização gradual sem metas explícitas, fortalecimento do setor privado e maior participação das estatais na infraestrutura sem comprometer as metas fiscais, já que seus gastos não entravam no resultado do setor público.',
     f'<b>CERTO.</b> As estatais ainda não tinham orçamento incluído no cálculo, só incorporado depois, com a criação da SEST. Assim, o governo podia gastar muito por meio delas sem afetar o resultado primário medido, que teria sido bem pior se as incluísse. {F}'),
    ('O I Plano Nacional de Desenvolvimento priorizou a integração nacional e o desenvolvimento regional, em um contexto de expansão das holdings estatais e de suas subsidiárias.',
     f'<b>CERTO.</b> O foco regional recaiu sobre Nordeste e Amazônia, com rodovias como a Transamazônica e a Cuiabá-Santarém. A estatização avançou com Telebrás, Siderbrás e outras holdings. Cuidado para não confundir o I PND com o Plano Estratégico de Desenvolvimento, anterior. {F}'),
    ('Segundo Jennifer Hermann, o crescimento com inflação em queda se explica por capacidade ociosa herdada, controle de preços e juros, contenção salarial e incentivos à oferta agrícola.',
     f'<b>CERTO.</b> A ociosidade permitia produzir mais sem pressionar preços; o governo arbitrou o conflito distributivo contra os trabalhadores; e subsídios ampliaram a oferta de alimentos. Esses fatores explicam por que a relação da curva de Phillips não se manifestou. {F}'),
    ('A melhora do balanço de pagamentos durante o milagre resultou principalmente da retração das importações, uma vez que o comércio internacional se contraía e os termos de troca pioravam.',
     f'<b>ERRADO.</b> O cenário externo era favorável: <b>liquidez abundante</b> (eurodólares), comércio mundial em expansão, <b>melhora dos termos de troca</b>, investimento estrangeiro e estímulo aos manufaturados. As importações <b>cresceram fortemente</b>, inclusive mais que as exportações em termos percentuais. {F}'),
    ('Apesar do superávit global do balanço de pagamentos, as transações correntes foram deficitárias e a dívida externa cresceu muito, com peso crescente de credores privados.',
     f'<b>CERTO.</b> O superávit vinha da entrada de capitais. Os empréstimos privados passaram a predominar sobre os de fontes multilaterais, puxados pelas empresas públicas, e o país começou a emitir bônus no exterior. A pegadinha é inferir de superávit no BP um superávit em conta corrente. {F}'),
    ('A Resolução 63 do CMN permitia que as empresas tomassem empréstimos diretamente no exterior, ao passo que a Lei 4.131 autorizava os bancos a captar fora para repassar internamente.',
     f'<b>ERRADO.</b> Os instrumentos estão <b>invertidos</b>: a <b>Resolução 63</b> permitia a captação externa pelos <b>bancos</b> para repasse às empresas; a <b>Lei 4.131</b> permitia o empréstimo <b>direto</b> das empresas com bancos estrangeiros. Ambos ligaram o sistema doméstico à liquidez internacional. {F}'),
    ('A modernização da agropecuária no período, apoiada em crédito rural, preços mínimos, mecanização, quimificação e pesquisa da Embrapa, foi acompanhada de ampla redistribuição de terras e melhora generalizada das condições do trabalhador rural.',
     f'<b>ERRADO.</b> Foi uma <b>modernização conservadora</b>: sem reforma agrária, reforçou a concentração de renda e riqueza, provocou desemprego, êxodo rural e trabalho temporário (boias-frias). Os ganhos de produtividade não chegaram ao trabalhador, excluído da legislação trabalhista. {F}'),
    ('As reformas do PAEG contribuíram para o milagre ao ampliar a arrecadação, criar títulos públicos reajustáveis e expandir o crédito ao consumidor, à habitação e ao campo.',
     f'<b>CERTO.</b> As ORTNs permitiram financiar o governo contornando a Lei da Usura; o crédito ao consumidor abriu mercado para duráveis; o SFH estimulou a construção civil; e o crédito rural apoiou a produtividade. Somam-se a capacidade ociosa, o cenário externo e a política expansionista. {F}'),
    ('A política monetária e creditícia do milagre foi expansionista, mas sua capacidade de elevar a produção foi limitada pela plena utilização do parque industrial herdado do período anterior.',
     f'<b>ERRADO.</b> O período anterior deixou <b>capacidade ociosa</b>, e justamente por isso a expansão de moeda e crédito impulsionou a produção sem forte pressão sobre preços. A política expansionista combinou retomada do investimento público e das estatais, estímulo às exportações e controle de preços. {F}'),
    ('Entre as críticas ao milagre está o crescimento desequilibrado, com bens de consumo duráveis avançando mais que os bens de produção, o que ampliou a dependência externa.',
     f'<b>CERTO.</b> Aumentou a dependência de insumos importados (petróleo e aço, sobretudo) e da dívida externa. Também houve descompasso entre indústria e agricultura e um modelo excludente, que beneficiou empresários e classe média e concentrou renda. {F}'),
    ('A leitura de que o "milagre não foi" milagre sustenta que o desempenho decorreu de fatores sobrenaturais à política, independentes do contexto externo e do regime autoritário.',
     f'<b>ERRADO.</b> A crítica é o oposto: o resultado se deve muito à <b>política econômica</b> e ao <b>contexto externo favorável</b>, e várias medidas, como o controle de preços, só puderam ser implementadas sob o <b>autoritarismo</b>. {F}'),
]

if __name__ == "__main__":
    make_deck("REVIEW::Economia::O Milagre Econômico Brasileiro (1968-1973)",
              "Economia - O Milagre Econômico Brasileiro (1968-1973).apkg", CARDS)
