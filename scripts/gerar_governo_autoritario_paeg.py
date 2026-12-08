#!/usr/bin/env python3
"""Gera deck Anki — Economia: O Governo Autoritário e as Reformas do PAEG (1964-1967).

Itens do edital: 4.5 Período 1962–1967 (PAEG).
Fonte: Anotações — O Governo Autoritário e as Reformas do PAEG (sem material do professor).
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
    ('O diagnóstico do PAEG atribuía a origem da inflação ao excesso de demanda e à política salarial, enxergando a expansão monetária como o mecanismo que apenas sancionava um conflito distributivo entre governo, empresas e trabalhadores.',
     f'<b>CERTO.</b> As parcelas pretendidas por governo (déficit público), empresas (crédito expansionista) e trabalhadores (reajustes acima da produtividade) superavam o produto, e a inflação "resolvia" a inconsistência. A pegadinha típica é apresentar a moeda como causa primária: para o plano, ela <b>propagava</b> e sancionava o problema. {F}'),
    ('O PAEG adotou um tratamento de choque contra a inflação, subordinando o crescimento à estabilização rápida e recusando qualquer mecanismo que permitisse conviver com preços em alta.',
     f'<b>ERRADO.</b> A estratégia foi <b>gradualista</b>: reduzir a inflação sem abandonar o crescimento, criando formas de conviver com ela, como a indexação. Também não se limitou à ortodoxia simplista: combinou reformas institucionais com contenção salarial, pois os trabalhadores eram o elo mais fraco do conflito distributivo. {F}'),
    ('A política monetária do PAEG foi rigidamente contracionista desde o primeiro ano, o que impediu qualquer crescimento dos meios de pagamento mesmo diante da entrada de recursos externos.',
     f'<b>ERRADO.</b> Ela foi <b>errática</b>: houve expansão dos meios de pagamento até o início de 1966, e contração significativa só a partir do segundo trimestre. O superávit do BP (empréstimos externos e importações baixas) elevou as reservas, que <b>não foram esterilizadas</b>. A proposta era controlar a inflação de procura sem ignorar a de custos. {F}'),
    ('A correção monetária introduzida no PAEG protegeu a receita dos impostos pagos com atraso e, aplicada aos títulos públicos, contornou o teto de juros da Lei da Usura, viabilizando o financiamento não inflacionário do déficit.',
     f'<b>CERTO.</b> Sob inflação alta, o limite legal de juros produzia taxas reais negativas e praticamente não havia mercado de dívida interna. Com a correção, os títulos ficaram atraentes e a poupança financeira cresceu. A mesma indexação, ao se generalizar, está na origem da <b>inflação inercial</b>. {F}'),
    ('A política de preços públicos realistas do PAEG reduziu a inflação de imediato, pois o reajuste das tarifas das estatais conteve os custos das empresas privadas.',
     f'<b>ERRADO.</b> Trata-se da <b>inflação corretiva</b>: no primeiro momento, o reajuste <b>acelera</b> os preços; só depois ajuda, ao reduzir o déficit das estatais e do setor público. O ajuste fiscal também envolveu corte de funcionários e do salário real do funcionalismo, redução do investimento público e reforma tributária. {F}'),
    ('Na fórmula salarial do PAEG, o reajuste considerava o salário real médio recente, a produtividade e parte da inflação prevista; como o governo subestimava sistematicamente essa previsão, os salários reais caíram mais do que o planejado.',
     f'<b>CERTO.</b> Atribuída a Simonsen, a fórmula usava a média real dos últimos dois anos, a produtividade e metade da inflação prevista (resíduo inflacionário). Quem fixava a previsão era o próprio governo, e a inflação efetiva sempre a superou. Os reajustes passaram a ser anuais. {F}'),
    ('A reforma tributária do PAEG substituiu impostos sobre o valor agregado por impostos em cascata e tornou o sistema progressivo, ao ampliar o peso da tributação sobre renda e riqueza.',
     f'<b>ERRADO.</b> Foi o contrário: os impostos <b>em cascata</b> deram lugar aos de <b>valor agregado</b> (como ICM e IPI), e criou-se o ISS. A arrecadação e a carga subiram, mas o sistema ficou <b>regressivo</b>, com predomínio de tributos indiretos, que pesam mais sobre os pobres. {F}'),
    ('No aspecto federativo, a reforma tributária descentralizou a arrecadação, transferindo aos estados e municípios os principais impostos e extinguindo repasses da União.',
     f'<b>ERRADO.</b> Houve <b>centralização</b> na União (IPI, renda, comércio exterior, territorial rural), com ICM nos estados e ISS e IPTU nos municípios. A redistribuição passou a se dar por fundos de participação (FPE e FPM). FGTS e PIS/PASEP foram fundos parafiscais, uma poupança privada compulsória. {F}'),
    ('Com a criação do Conselho Monetário Nacional e do Banco Central, o Banco do Brasil perdeu toda função de autoridade monetária, passando a atuar como um banco comercial comum.',
     f'<b>ERRADO.</b> O BB seguiu como banqueiro do governo e, pela <b>conta-movimento</b>, recebia reservas automaticamente do Banco Central, podendo expandir crédito sem limite e alterar a oferta de moeda. A conta deveria ser temporária, mas durou até os anos 1980. O orçamento monetário ainda absorveu gastos de natureza fiscal. {F}'),
    ('Ao Conselho Monetário Nacional coube estabelecer normas, diretrizes e metas da política monetária, enquanto o Banco Central ficou com a execução, incluindo o monopólio da emissão e as funções de banco dos bancos.',
     f'<b>CERTO.</b> O BC assumiu funções da extinta SUMOC e algumas do BB: emissão (extinta a Caixa de Amortização, ligada ao Tesouro), compulsório, redesconto, mercado aberto, câmbio, reservas e fiscalização. A banca costuma inverter normatização (CMN) e execução (BC). {F}'),
    ('No Sistema Financeiro da Habitação, o BNH emprestava diretamente às famílias, financiado exclusivamente por recursos do orçamento federal.',
     f'<b>ERRADO.</b> O BNH era o <b>banco dos bancos</b> do sistema, repassando recursos, e não emprestava à população; os agentes eram caixas econômicas, sociedades de crédito imobiliário e associações de poupança e empréstimo. As fontes eram letras imobiliárias, FGTS e caderneta de poupança. {F}'),
    ('A reforma do mercado de capitais segmentou o sistema financeiro à moda norte-americana, e as financeiras, voltadas ao crédito ao consumidor, ajudaram a suprir uma lacuna que o Plano de Metas deixara na formação do mercado consumidor.',
     f'<b>CERTO.</b> Cada instituição ocupava um nicho: bancos comerciais (curto prazo), de investimento (médio e longo), de desenvolvimento (fomento), instituições habitacionais e financeiras. Bolsa e corretoras ficaram subordinadas ao Banco Central, pois a CVM só surgiria depois. Incentivos fiscais estimularam um boom na bolsa. {F}'),
    ('Na reforma do setor externo, o PAEG manteve o câmbio múltiplo e os limites quantitativos às importações, e preservou as restrições à remessa de lucros aprovadas no governo Goulart.',
     f'<b>ERRADO.</b> O câmbio foi <b>unificado</b> com forte desvalorização da taxa oficial, os limites quantitativos deram lugar à <b>tarifa</b>, e a lei de remessa de lucros foi <b>revogada</b>. Houve ainda renegociação da dívida, garantias ao capital externo e canais de captação (Lei 4.131 direta pelas empresas; Resolução 63 via bancos). {F}'),
    ('O PAEG reduziu fortemente a inflação, mas o aperto de crédito e os juros altos foram acompanhados de falências e concordatas, sobretudo de pequenas e médias empresas, além de capacidade ociosa e crescimento modesto.',
     f'<b>CERTO.</b> A leitura é a de um trade-off do tipo curva de Phillips, inferido pela desaceleração do produto e pela queda da indústria, já que ainda não havia pesquisa mensal de emprego do IBGE. Não afirme que há dados diretos de desemprego: essa é a armadilha. {F}'),
    ('Para Lara Resende, a insistência do governo em políticas ortodoxas explica-se principalmente por sua eficácia decisiva contra a inflação, e as reformas institucionais do PAEG teriam sido irrelevantes para o ciclo de crescimento posterior.',
     f'<b>ERRADO.</b> Para Lara Resende, a ortodoxia não foi determinante contra a inflação: serviu para <b>recuperar a confiança do capital estrangeiro</b>, diante da restrição do BP (importações incomprimíveis e exportações lentas). As reformas sanearam o setor público, reconstruíram o financiamento e abriram espaço a novo ciclo. {F}'),
]

if __name__ == "__main__":
    make_deck("REVIEW::Economia::O Governo Autoritário e as Reformas do PAEG (1964-1967)",
              "Economia - O Governo Autoritário e as Reformas do PAEG (1964-1967).apkg", CARDS)
