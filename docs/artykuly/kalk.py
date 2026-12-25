"""Strony kalkulatorów (v0.25) – wywoływane z pages.py.

Tworzy w site/:
  kalkulatory/                      + en/calculators/                  – spis
  kalkulatory/rata-kredytu/         + en/calculators/loan-payment/
  kalkulatory/cel-oszczednosciowy/  + en/calculators/savings-goal/
  kalkulatory/koszt-pozyczki-rrso/  + en/calculators/loan-cost-apr/
  kalkulatory/poduszka-finansowa/   + en/calculators/emergency-fund/
  assets/kalk.js                    (kopia docs/artykuly/kalk_src.js)
Zwraca wiersze do sitemap.xml: [(pl_path, en_path)].
Liczby w przykładach liczy Python przy budowaniu (te same wzory co kalk.js), więc tekst zgadza się z kalkulatorem.
"""
import os,json,html,hashlib,math
esc=lambda s:html.escape(str(s),quote=True)
HERE=os.path.dirname(os.path.abspath(__file__))

def zl(x,lang='pl'):
    r=round(x);s=f'{r:,}'.replace(',','\u00a0' if lang=='pl' else ',')
    if lang=='pl' and abs(r)<10000:s=str(r)  # jak Intl pl-PL: bez spacji w liczbach 4-cyfrowych
    return s+('\u00a0zł' if lang=='pl' else '\u00a0PLN')
def pc(x,lang='pl',d=1):
    s=f'{x:.{d}f}'
    return (s.replace('.',',') if lang=='pl' else s)+'%'

# ---------- przykłady liczone przy budowaniu ----------
def annuity(A,years,rate):
    n=round(years*12);r=rate/100/12;P=A*r/(1-(1+r)**-n) if r else A/n;return P,P*n-A
def decreasing(A,years,rate):
    n=round(years*12);r=rate/100/12;c=A/n;return c+A*r,c+c*r,A*r*(n+1)/2
def need(T,H,N,rate,belka=True):
    i=rate/100*(0.81 if belka else 1)/12;g=(1+i)**N
    D=(T-H*g)*i/(g-1) if i else (T-H)/N;return max(0,D)
def time_to(T,H,D,rate,belka=True):
    i=rate/100*(0.81 if belka else 1)/12;b=H;n=0
    while b<T and n<1200:b=b*(1+i)+D;n+=1
    return n,b
def apr_once(K,S,d):return ((S/K)**(365/d)-1)*100
def apr_inst(K,R,n):
    lo,hi=0.0,10.0
    for _ in range(200):
        m=(lo+hi)/2
        if R*(1-(1+m)**-n)/m-K>0:lo=m
        else:hi=m
    return ((1+lo)**12-1)*100
def legal_limit(K,d,maxint=14.5):
    mp=0.05*K if d<30 else min(0.1*K+0.1*K*d/365,0.45*K);return mp+K*maxint/100*d/365

LIM_IKE,LIM_IKZE=30099,12039.6  # limity 2027
def oki_cmp(start,monthly,years,rate,safe,pit):
    """Ten sam model co okiCmp w kalk_src.js."""
    r=rate/100/12;n=years*12;free=25000 if safe else 100000
    def run(limit):
        acc=out=op=rel=0.0;room=limit;left=start
        for m in range(n):
            if m%12==0:room=limit
            d=monthly+left;left=0;a=min(d,room);room-=a;rel+=a*pit/100
            acc=(acc+a)*(1+r);out=(out+d-a)*(1+(r*0.81 if safe else r));op+=d-a
        return acc,(out if safe else out-max(0,out-op)*0.19),rel
    pl=run(0);ik=run(LIM_IKE);iz=run(LIM_IKZE);b=start;tax=due=0.0
    for y in range(years):
        sm=0.0
        for m in range(12):
            b=(b+monthly)*(1+r);sm+=b
            if m==4:b-=due;tax+=due;due=0.0
        due=max(0,sm/12-free)*(0.0085 if y==0 else 0.0071)
    b-=due;tax+=due
    return dict(plain=pl[1],oki=b,ike=ik[0]+ik[1],ikze=iz[0]*0.9+iz[1]+iz[2],paid=start+monthly*n,tax=tax,relief=iz[2])

E={}
OA=oki_cmp(0,500,10,6,False,12);OB=oki_cmp(0,1000,25,6,False,32);OC=oki_cmp(60000,0,5,4,True,12)
P1,I1=annuity(300000,25,7.5);D1f,D1l,DI1=decreasing(300000,25,7.5);P1b,_=annuity(300000,25,8.5);P15,I15=annuity(300000,15,7.5)
E.update(P1=P1,I1=I1,D1f=D1f,D1l=D1l,DI1=DI1,P1b=P1b,P15=P15,I15=I15)
S1=math.ceil(need(20000,0,24,5));S1n=20000/24;N2,B2=time_to(20000,0,500,5)
E.update(S1=S1,S1n=S1n,N2=N2)
A1=apr_once(1000,1100,30);L1=legal_limit(1000,30);A2=apr_inst(3000,330,12);L2=legal_limit(3000,365);BANK1=1000*(1.12**(30/365)-1)
E.update(A1=A1,L1=L1,A2=A2,L2=L2,BANK1=BANK1)

# ---------- elementy formularzy ----------
def field(name,label,val,suf='',step='any',mn='0',mx='',cls='',hint=''):
    mxa=f' max="{mx}"' if mx else ''
    h=f'<span class="kc-hint">{hint}</span>' if hint else ''
    return (f'<label class="kc-f{(" "+cls) if cls else ""}"><span>{label}</span><span class="kc-in"><input type="number" inputmode="decimal" name="{name}" value="{val}" step="{step}" min="{mn}"{mxa}>'
            f'<em>{suf}</em></span>{h}</label>')
def segm(name,label,opts,on):
    b=''.join(f'<button type="button" data-v="{v}" class="{"on" if v==on else ""}" aria-pressed="{"true" if v==on else "false"}">{t}</button>' for v,t in opts)
    return f'<div class="kc-f"><span>{label}</span><div class="kc-seg" data-seg="{name}" role="group" aria-label="{esc(label)}">{b}</div></div>'

def calc_box(key,form,extra=''):
    return (f'<div class="kc" data-calc="{key}"><form class="kc-form" autocomplete="off">{form}</form>'
            f'<div class="kc-res" aria-live="polite"><div class="kc-out"></div></div>{extra}</div>')

# ---------- treści ----------
def pages(lang):
    pl=lang=='pl';C='zł' if pl else 'PLN'
    z=lambda x:zl(x,lang);p=lambda x,d=1:pc(x,lang,d)
    G=(lambda s:'/a/'+s+'/') if pl else (lambda s:'/en/a/'+s+'/')
    out=[]
    # 1. rata kredytu
    form=(field('amount','Kwota kredytu' if pl else 'Loan amount',300000,C,'1000')+field('years','Okres' if pl else 'Term',25,'lat' if pl else 'years','1','1','50')+
          field('rate','Oprocentowanie roczne' if pl else 'Annual interest rate',7.5,'%','0.01','0','30',hint='marża banku + stawka referencyjna' if pl else 'bank margin + reference rate')+
          segm('type','Rodzaj rat' if pl else 'Payment type',[('eq','Równe' if pl else 'Equal'),('dec','Malejące' if pl else 'Decreasing')],'eq'))
    extra=f'<details class="kc-sched"><summary>{"Harmonogram rok po roku" if pl else "Year-by-year schedule"}</summary><div class="kc-table"></div></details>'
    if pl:
        txt=f'''<h2>Jak liczymy ratę?</h2>
<p>Przy <strong>ratach równych</strong> (annuitetowych) co miesiąc płacisz tyle samo, ale proporcje się zmieniają: na początku prawie cała rata to odsetki, a pod koniec – głównie kapitał. Ratę wylicza wzór: <em>rata = K × r / (1 − (1 + r)<sup>−n</sup>)</em>, gdzie K to kwota kredytu, r – oprocentowanie miesięczne (roczne ÷ 12), a n – liczba rat.</p>
<p>Przy <strong>ratach malejących</strong> część kapitałowa jest stała (kwota ÷ liczba rat), a odsetki liczone są od malejącego salda. Pierwsze raty są wyraźnie wyższe, ale łącznie oddajesz mniej.</p>
<h2>Przykład: 300 000 zł na 25 lat przy 7,5%</h2>
<ul><li><strong>Raty równe:</strong> {z(P1)} miesięcznie, odsetki łącznie <strong>{z(I1)}</strong>.</li>
<li><strong>Raty malejące:</strong> pierwsza rata {z(D1f)}, ostatnia {z(D1l)}, odsetki łącznie <strong>{z(DI1)}</strong> – o {z(I1-DI1)} mniej.</li>
<li><strong>Ten sam kredyt na 15 lat</strong> (raty równe): {z(P15)} miesięcznie, ale odsetki spadają do {z(I15)}. Krótszy okres to wyższa rata, ale nawet o {z(I1-I15)} mniej oddanych bankowi.</li></ul>
<h2>Co się stanie, gdy stopy wzrosną?</h2>
<p>Większość kredytów w Polsce ma oprocentowanie zmienne: marżę banku plus stawkę referencyjną, która podąża za stopami NBP. Wzrost oprocentowania o 1 punkt procentowy (z 7,5% do 8,5%) podnosi ratę w naszym przykładzie do {z(P1b)}, czyli o <strong>{z(P1b-P1)} miesięcznie</strong>. Dlatego kalkulator zawsze pokazuje ten scenariusz – warto mieć w budżecie zapas właśnie na taką podwyżkę.</p>
<h2>Czego kalkulator nie uwzględnia</h2>
<p>Prowizji, ubezpieczeń, kosztu konta czy wyceny nieruchomości. Te koszty widać w <strong>RRSO</strong> z oferty banku – porównując kredyty, patrz właśnie na RRSO, a nie tylko na oprocentowanie. Pełny koszt krótkich pożyczek policzysz w <a href="/kalkulatory/koszt-pozyczki-rrso/">kalkulatorze RRSO</a>.</p>'''
        faq=[('Raty równe czy malejące – co wybrać?','Raty malejące są tańsze w sumie, ale na starcie wyraźnie droższe, więc bank wymaga wtedy wyższej zdolności kredytowej. Raty równe dają przewidywalny, niższy początkowo wydatek. Jeśli stać Cię na wyższe raty na początku – malejące oszczędzają odsetki; jeśli liczy się bezpieczny budżet – wybierz równe i nadpłacaj, gdy możesz.'),
             ('Czy nadpłata kredytu się opłaca?','Najczęściej tak: każda nadpłata zmniejsza kapitał, od którego liczone są odsetki. Przy kredycie o zmiennym oprocentowaniu bank nie może pobrać opłaty za wcześniejszą spłatę po upływie 3 lat od zawarcia umowy. Przed nadpłatą upewnij się jednak, że masz poduszkę finansową.'),
             ('Dlaczego moja rata w banku różni się od wyniku?','Banki liczą odsetki według dokładnej liczby dni w miesiącu, mogą doliczać ubezpieczenia i zaokrąglać inaczej. Kalkulator pokazuje model uproszczony – różnice zwykle wynoszą kilka–kilkanaście złotych.'),
             ('Jaki okres kredytu wybrać?','Im dłuższy okres, tym niższa rata, ale tym więcej odsetek. Dobra praktyka: rata kredytu (z innymi długami) nie powinna przekraczać ok. 30–40% Twoich dochodów netto, a w budżecie powinien zostać zapas na wzrost stóp.')]
        rel=[('jak-wyjsc-z-dlugow','Jak wyjść z długów: metoda kuli śnieżnej i lawiny'),('rpp-grudzien-2026-stopy-bez-zmian-raty-2027','RPP w grudniu: co z ratami w 2027?'),('budzet-miesieczny','Jak ustalić budżet miesięczny?')]
        out.append(dict(slug='rata-kredytu',title='Kalkulator raty kredytu – raty równe i malejące',h1='Kalkulator raty kredytu',
            desc='Policz ratę kredytu hipotecznego lub gotówkowego: raty równe i malejące, suma odsetek, harmonogram rok po roku i scenariusz wzrostu stóp o 1 p.p.',
            lead='Wpisz kwotę, okres i oprocentowanie – zobaczysz miesięczną ratę, ile oddasz bankowi w odsetkach i co się stanie, gdy stopy wzrosną.',
            calc=calc_box('loan',form,extra),txt=txt,faq=faq,rel=rel,emo='🏠'))
    else:
        txt=f'''<h2>How the payment is calculated</h2>
<p>With <strong>equal (annuity) payments</strong> you pay the same amount every month, but the split changes: at first almost the whole payment is interest, towards the end it is mostly principal. The formula is <em>payment = L × r / (1 − (1 + r)<sup>−n</sup>)</em>, where L is the loan amount, r the monthly rate (annual ÷ 12) and n the number of payments.</p>
<p>With <strong>decreasing payments</strong> the principal part is fixed (amount ÷ number of payments) and interest is charged on the shrinking balance. The first payments are much higher, but in total you repay less.</p>
<h2>Example: PLN 300,000 over 25 years at 7.5%</h2>
<ul><li><strong>Equal payments:</strong> {z(P1)} a month, total interest <strong>{z(I1)}</strong>.</li>
<li><strong>Decreasing payments:</strong> first payment {z(D1f)}, last {z(D1l)}, total interest <strong>{z(DI1)}</strong> – {z(I1-DI1)} less.</li>
<li><strong>The same loan over 15 years</strong> (equal payments): {z(P15)} a month, but interest drops to {z(I15)}. A shorter term means a higher payment, but up to {z(I1-I15)} less paid to the bank.</li></ul>
<h2>What if rates go up?</h2>
<p>Most loans in Poland have a variable rate: the bank's margin plus a reference rate that follows the central bank. A 1-percentage-point rise (from 7.5% to 8.5%) lifts the payment in our example to {z(P1b)}, i.e. <strong>{z(P1b-P1)} more a month</strong>. That is why the calculator always shows this scenario – keep a buffer in your budget for exactly this.</p>
<h2>What the calculator leaves out</h2>
<p>Fees, insurance, account costs or property valuation. These are reflected in the <strong>APR</strong> in the bank's offer – when comparing loans, look at the APR, not just the interest rate. For short loans, use the <a href="/en/calculators/loan-cost-apr/">APR calculator</a>.</p>'''
        faq=[('Equal or decreasing payments – which to choose?','Decreasing payments are cheaper overall but much more expensive at the start, so the bank requires higher creditworthiness. Equal payments give a predictable, lower initial cost. If you can afford higher payments early on, decreasing payments save interest; if a safe budget matters more, choose equal payments and overpay when you can.'),
             ('Is overpaying a loan worth it?','Usually yes: every overpayment reduces the principal on which interest is charged. In Poland, for variable-rate loans the bank cannot charge an early-repayment fee once 3 years have passed since the agreement was signed. Before overpaying, make sure you have an emergency fund.'),
             ('Why does my bank payment differ from the result?','Banks calculate interest using the exact number of days in each month, may add insurance and round differently. The calculator shows a simplified model – differences are usually a few to a dozen złoty.'),
             ('What term should I choose?','The longer the term, the lower the payment but the more interest. A good rule: your loan payment (together with other debts) should not exceed about 30–40% of your net income, with room left in the budget for rising rates.')]
        rel=[('how-to-get-out-of-debt-the-snowball-and-avalanche-methods-step-by-step','How to get out of debt: snowball and avalanche'),('polish-central-bank-holds-rates-in-december-what-about-loan-payments-in-2027','Rates on hold in December: what about loan payments in 2027?'),('how-do-i-set-a-monthly-budget','How do I set a monthly budget?')]
        out.append(dict(slug='loan-payment',title='Loan payment calculator – equal and decreasing payments',h1='Loan payment calculator',
            desc='Calculate your mortgage or cash loan payment: equal and decreasing payments, total interest, a year-by-year schedule and a +1 pp rate scenario.',
            lead='Enter the amount, term and interest rate to see your monthly payment, how much interest you will pay the bank and what happens if rates rise.',
            calc=calc_box('loan',form,extra),txt=txt,faq=faq,rel=rel,emo='🏠'))
    # 2. cel oszczędnościowy
    form=(segm('mode','Co chcesz policzyć?' if pl else 'What do you want to know?',[('need','Ile odkładać' if pl else 'How much to save'),('time','Ile to potrwa' if pl else 'How long it takes')],'need')+
          field('target','Twój cel' if pl else 'Your goal',20000,C,'100')+field('have','Masz już odłożone' if pl else 'Already saved',0,C,'100')+
          field('months','W ile miesięcy?' if pl else 'In how many months?',24,'mies.' if pl else 'mo.','1','1','600',cls='f-months')+
          field('deposit','Ile możesz odkładać miesięcznie?' if pl else 'How much can you save a month?',500,C,'10',cls='f-deposit')+
          field('rate','Oprocentowanie oszczędności' if pl else 'Savings interest rate',5,'%','0.1','0','20',hint='konto oszczędnościowe, lokata, obligacje' if pl else 'savings account, deposit, bonds')+
          f'<label class="kc-chk"><input type="checkbox" name="belka" checked> {"Uwzględnij podatek Belki (19%)" if pl else "Include 19% Polish capital gains tax (Belka)"}</label>')
    if pl:
        txt=f'''<h2>Jak to działa?</h2>
<p>Kalkulator działa w dwie strony. <strong>„Ile odkładać”</strong> podpowie, jaką kwotę przelewać co miesiąc, żeby w wybranym czasie dojść do celu. <strong>„Ile to potrwa”</strong> – ile miesięcy zajmie uzbieranie celu przy wpłacie, na którą Cię stać. W obu przypadkach liczymy procent składany z kapitalizacją miesięczną: odsetki z każdego miesiąca też zaczynają zarabiać.</p>
<h2>Przykład: 20 000 zł w 2 lata</h2>
<p>Bez żadnych odsetek trzeba by odkładać {z(S1n)} miesięcznie. Na koncie oszczędnościowym oprocentowanym na 5% (po podatku Belki) wystarczy ok. <strong>{z(S1)}</strong> – resztę dopłacą odsetki. A jeśli możesz odkładać 500 zł miesięcznie, cel osiągniesz po <strong>{N2} miesiącach</strong>.</p>
<p>Różnica na krótkim dystansie jest niewielka, ale rośnie z czasem – im dłuższy horyzont, tym większą część celu „dopłaca” procent składany. Więcej o tym mechanizmie przeczytasz w poradniku <a href="{G('procent-skladany')}">Procent składany: najprostsze wyjaśnienie</a>.</p>
<h2>Podatek Belki</h2>
<p>Od odsetek z kont oszczędnościowych i lokat bank pobiera 19% podatku od zysków kapitałowych. Kalkulator domyślnie go uwzględnia, w uproszczeniu obniżając oprocentowanie o 19%. Bez podatku oszczędzasz np. na koncie IKE (po spełnieniu warunków wypłaty).</p>
<h2>Jak zamienić wynik w nawyk?</h2>
<ol><li>Ustaw <strong>stałe zlecenie</strong> na dzień wypłaty – wtedy oszczędzanie dzieje się samo (<a href="{G('automatyczne-odkladanie')}">jak to zrobić krok po kroku</a>).</li>
<li>Trzymaj pieniądze na cel na <strong>osobnym subkoncie</strong>, żeby nie mieszały się z codziennymi wydatkami.</li>
<li>Wpisz cel w <a href="/#tracker">Money Trackrr</a> – zobaczysz pasek postępu i prognozę, kiedy go osiągniesz.</li></ol>'''
        faq=[('Jakie oprocentowanie wpisać?','Takie, jakie realnie dostajesz: z konta oszczędnościowego, lokaty albo obligacji. Pamiętaj, że promocyjne oprocentowanie często obowiązuje tylko przez kilka miesięcy lub do limitu kwoty – na dłuższy cel bezpieczniej wpisać niższą, stałą stawkę.'),
             ('Czy inflacja zjada moje oszczędności?','Tak – jeśli oprocentowanie po podatku jest niższe od inflacji, realna wartość pieniędzy spada. Kalkulator pokazuje kwoty nominalne. Przy długich celach warto podnieść cel o kilka procent rocznie albo szukać produktów chroniących przed inflacją, jak obligacje indeksowane.'),
             ('Ile procent wypłaty odkładać?','Popularna zasada 50/30/20 mówi o 20% dochodu na oszczędności i spłatę długów. To punkt odniesienia, nie obowiązek – lepiej zacząć od 5% regularnie niż od 20% raz na jakiś czas.'),
             ('Co najpierw: cel czy poduszka finansowa?','Najpierw poduszka finansowa na 3–6 miesięcy wydatków. Bez niej każdy nieplanowany wydatek zmusi Cię do sięgnięcia po pieniądze z celu albo – co gorsze – po pożyczkę.')]
        rel=[('procent-skladany','Procent składany: najprostsze wyjaśnienie'),('jak-zalozyc-konto-oszczednosciowe','Jak założyć konto oszczędnościowe?'),('obligacje-skarbowe-jak-wybrac','Obligacje skarbowe krok po kroku'),('zasada-50-30-20','Zasada 50/30/20 w praktyce')]
        out.append(dict(slug='cel-oszczednosciowy',title='Kalkulator oszczędzania – ile odkładać miesięcznie na cel',h1='Kalkulator celu oszczędnościowego',
            desc='Policz, ile odkładać co miesiąc, żeby uzbierać na cel – albo ile to potrwa. Procent składany, podatek Belki i wykres oszczędności.',
            lead='Wakacje, wkład własny, nowy laptop? Wpisz cel i sprawdź, ile odkładać miesięcznie albo kiedy go osiągniesz – z odsetkami i podatkiem Belki.',
            calc=calc_box('save',form),txt=txt,faq=faq,rel=rel,emo='🎯'))
    else:
        txt=f'''<h2>How it works</h2>
<p>The calculator works both ways. <strong>“How much to save”</strong> tells you how much to transfer each month to reach your goal in the chosen time. <strong>“How long it takes”</strong> shows how many months it will take at a deposit you can afford. Both use compound interest with monthly compounding: each month's interest starts earning too.</p>
<h2>Example: PLN 20,000 in 2 years</h2>
<p>With no interest at all you would need to save {z(S1n)} a month. On a savings account paying 5% (after Polish capital gains tax) about <strong>{z(S1)}</strong> is enough – interest covers the rest. And if you can save PLN 500 a month, you will reach the goal after <strong>{N2} months</strong>.</p>
<p>Over a short horizon the difference is small, but it grows with time – the longer the horizon, the bigger the part of the goal paid for by compound interest. Read more in <a href="{G('compound-interest-the-simplest-explanation')}">Compound interest: the simplest explanation</a>.</p>
<h2>Capital gains tax (“Belka tax”)</h2>
<p>In Poland, banks withhold 19% capital gains tax on interest from savings accounts and deposits. The calculator includes it by default, simply reducing the rate by 19%. Tax-free saving is possible, for example, in an IKE retirement account (if the withdrawal conditions are met).</p>
<h2>Turn the result into a habit</h2>
<ol><li>Set up a <strong>standing order</strong> for payday so saving happens on its own (<a href="{G('how-do-i-set-up-automatic-saving')}">step-by-step guide</a>).</li>
<li>Keep the money in a <strong>separate sub-account</strong> so it does not mix with everyday spending.</li>
<li>Add the goal in <a href="/#tracker">Money Trackrr</a> – you will see a progress bar and a forecast of when you will reach it.</li></ol>'''
        faq=[('What interest rate should I enter?','The rate you really get: from a savings account, deposit or bonds. Promotional rates often last only a few months or up to a limit – for a longer goal it is safer to enter a lower, steady rate.'),
             ('Does inflation eat my savings?','Yes – if the after-tax rate is below inflation, the real value of your money falls. The calculator shows nominal amounts. For long-term goals, raise the target by a few percent a year or look at inflation-protected products such as inflation-linked bonds.'),
             ('What percentage of my pay should I save?','The popular 50/30/20 rule suggests 20% of income for savings and debt repayment. It is a reference point, not a must – saving 5% regularly beats 20% once in a while.'),
             ('Goal or emergency fund first?','An emergency fund covering 3–6 months of expenses comes first. Without it, any unexpected cost will force you to dip into your goal money – or, worse, take a loan.')]
        rel=[('compound-interest-the-simplest-explanation','Compound interest: the simplest explanation'),('how-do-i-open-a-savings-account-at-my-bank','How do I open a savings account?'),('polish-treasury-savings-bonds-step-by-step-ror-coi-or-edo-which-to-choose','Polish treasury savings bonds step by step'),('the-50-30-20-rule-in-practice','The 50/30/20 rule in practice')]
        out.append(dict(slug='savings-goal',title='Savings goal calculator – how much to save each month',h1='Savings goal calculator',
            desc='Work out how much to save each month to reach a goal – or how long it will take. Compound interest, Polish capital gains tax and a savings chart.',
            lead='Holiday, home deposit, new laptop? Enter your goal and see how much to save a month or when you will get there – with interest and tax.',
            calc=calc_box('save',form),txt=txt,faq=faq,rel=rel,emo='🎯'))
    # 3. koszt pożyczki / RRSO
    form=(field('amount','Ile dostajesz na konto?' if pl else 'How much do you receive?',1000,C,'50')+
          segm('mode','Jak spłacasz?' if pl else 'How do you repay?',[('once','Jednorazowo' if pl else 'In one go'),('inst','W ratach' if pl else 'In instalments')],'once')+
          f'<div class="f-once">'+field('repay','Ile oddajesz łącznie?' if pl else 'How much do you repay in total?',1100,C,'10')+field('days','Po ilu dniach?' if pl else 'After how many days?',30,'dni' if pl else 'days','1','1','3650')+'</div>'+
          f'<div class="f-inst" hidden>'+field('inst','Wysokość raty' if pl else 'Instalment',100,C,'10')+field('count','Liczba rat miesięcznych' if pl else 'Number of monthly instalments',12,'','1','1','120')+'</div>')
    if pl:
        txt=f'''<h2>Co to jest RRSO?</h2>
<p><strong>Rzeczywista roczna stopa oprocentowania</strong> pokazuje całkowity koszt pożyczki – odsetki, prowizje, opłaty – w przeliczeniu na rok. Dzięki temu można porównać pożyczkę na 30 dni z kredytem na 3 lata. Prowizja 100 zł wygląda niewinnie, ale zapłacona za miesiąc korzystania z 1000 zł daje RRSO liczone w setkach procent.</p>
<h2>Przykłady</h2>
<ul><li><strong>Chwilówka:</strong> dostajesz 1000 zł, po 30 dniach oddajesz 1100 zł. Koszt to 100 zł, czyli ok. 3,33 zł dziennie, a RRSO wynosi ok. <strong>{p(A1,0)}</strong>. Ta sama kwota w kredycie z RRSO 12% kosztowałaby ok. {z(BANK1)}.</li>
<li><strong>Pożyczka ratalna:</strong> dostajesz 3000 zł, oddajesz 12 rat po 330 zł. Łącznie 3960 zł, czyli 960 zł kosztu i RRSO ok. <strong>{p(A2,0)}</strong>.</li></ul>
<h2>Limity kosztów w Polsce</h2>
<p>Kalkulator sprawdza wynik z ustawowymi limitami dla kredytu konsumenckiego (stan na grudzień 2026):</p>
<ul><li><strong>Koszty pozaodsetkowe</strong> (prowizje, opłaty): przy okresie krótszym niż 30 dni maksymalnie <strong>5%</strong> kwoty; przy co najmniej 30 dniach – <strong>10% kwoty + 10% za każdy rok</strong>, ale nigdy więcej niż <strong>45%</strong> kwoty (art. 36a ustawy o kredycie konsumenckim).</li>
<li><strong>Odsetki maksymalne</strong> to dwukrotność odsetek ustawowych, czyli 2 × (stopa referencyjna NBP + 3,5 p.p.). Przy stopie referencyjnej 3,75% daje to <strong>14,5% rocznie</strong>.</li></ul>
<p>W pierwszym przykładzie (1000 zł na 30 dni) łączny dopuszczalny koszt to ok. {z(L1)}, więc 100 zł mieści się w limicie. Gdyby pożyczkodawca chciał 1300 zł zwrotu, kalkulator pokaże ostrzeżenie. Limit nie oznacza jednak, że pożyczka jest tania – nawet legalna chwilówka ma RRSO kilkaset razy wyższe niż lokata.</p>
<h2>Uważaj na pętlę zadłużenia</h2>
<p>Najdroższa jest pożyczka brana na spłatę poprzedniej pożyczki. Jeśli brakuje Ci do wypłaty, najpierw sprawdź tańsze wyjścia: rozmowę z wierzycielem o odroczeniu, debet w banku, pomoc rodziny. O tym, przed czym ostrzega UOKiK, piszemy w artykule <a href="{G('chwilowki-petla-zadluzenia-uokik-swieta-2026')}">Pożyczka na spłatę pożyczki</a>.</p>'''
        faq=[('Czy RRSO z kalkulatora jest takie samo jak w umowie?','To przybliżenie. Ustawowe RRSO liczy się według dokładnych dat wszystkich płatności, więc wynik z umowy może się nieco różnić. Do porównania ofert i oceny, czy pożyczka jest droga, przybliżenie w zupełności wystarcza.'),
             ('Co wliczyć do kwoty „ile oddajesz”?','Wszystko, co zapłacisz: kapitał, odsetki, prowizję, opłaty przygotowawcze, obowiązkowe ubezpieczenie czy dodatkowe usługi. A do „ile dostajesz” – tylko kwotę, która realnie trafi na Twoje konto.'),
             ('Co zrobić, gdy koszt przekracza limit?','Sprawdź umowę i formularz informacyjny. Koszty ponad limit są z mocy prawa nienależne. Możesz zwrócić się do Rzecznika Finansowego, miejskiego lub powiatowego rzecznika konsumentów albo zgłosić sprawę do UOKiK.'),
             ('Czy „darmowa pierwsza pożyczka” jest naprawdę darmowa?','Bywa, ale tylko przy terminowej spłacie i często jedynie przy pierwszej pożyczce. Opóźnienie uruchamia odsetki za opóźnienie i koszty windykacji. Zawsze sprawdź, ile kosztuje druga pożyczka.')]
        rel=[('chwilowki-petla-zadluzenia-uokik-swieta-2026','Pożyczka na spłatę pożyczki: UOKiK ostrzega'),('jak-wyjsc-z-dlugow','Jak wyjść z długów krok po kroku'),('poduszka-finansowa','Poduszka finansowa – ile odkładać?')]
        src=[('Ustawa o kredycie konsumenckim (tekst jednolity, Dz.U. 2025 poz. 1362)','https://eli.gov.pl/api/acts/DU/2025/1362/text/T/D20251362L.pdf'),
             ('Ustawa z 6 października 2022 r. o zmianie ustaw w celu przeciwdziałania lichwie (Dz.U. 2022 poz. 2339)','https://api.sejm.gov.pl/eli/acts/DU/2022/2339/text.pdf'),
             ('NBP – podstawowe stopy procentowe','https://nbp.pl/polityka-pieniezna/decyzje-rpp/podstawowe-stopy-procentowe-nbp/')]
        out.append(dict(slug='koszt-pozyczki-rrso',title='Kalkulator RRSO – ile naprawdę kosztuje chwilówka lub pożyczka',h1='Kalkulator kosztu pożyczki i RRSO',
            desc='Sprawdź prawdziwy koszt chwilówki lub pożyczki ratalnej: RRSO, koszt dzienny i porównanie z ustawowymi limitami kosztów w Polsce.',
            lead='Wpisz, ile dostajesz i ile oddajesz. Zobaczysz RRSO, koszt każdego dnia pożyczki i czy oferta mieści się w ustawowych limitach.',
            calc=calc_box('cost',form),txt=txt,faq=faq,rel=rel,src=src,emo='💳'))
    else:
        txt=f'''<h2>What is APR?</h2>
<p>The <strong>annual percentage rate</strong> shows the total cost of a loan – interest, fees and charges – expressed per year. This lets you compare a 30-day loan with a 3-year one. A PLN 100 fee looks harmless, but paid for one month of using PLN 1,000 it means an APR in the hundreds of percent.</p>
<h2>Examples</h2>
<ul><li><strong>Payday loan:</strong> you receive PLN 1,000 and repay PLN 1,100 after 30 days. The cost is PLN 100, about PLN 3.33 a day, and the APR is about <strong>{p(A1,0)}</strong>. The same amount at a 12% APR would cost about {z(BANK1)}.</li>
<li><strong>Instalment loan:</strong> you receive PLN 3,000 and repay 12 instalments of PLN 330. That is PLN 3,960 in total, PLN 960 in cost and an APR of about <strong>{p(A2,0)}</strong>.</li></ul>
<h2>Legal cost limits in Poland</h2>
<p>The calculator checks the result against the statutory limits for consumer credit (as of December 2026):</p>
<ul><li><strong>Non-interest costs</strong> (fees, charges): for a term shorter than 30 days, at most <strong>5%</strong> of the amount; for at least 30 days – <strong>10% of the amount + 10% per year</strong>, but never more than <strong>45%</strong> of the amount (Art. 36a of the Consumer Credit Act).</li>
<li><strong>Maximum interest</strong> is twice the statutory interest rate, i.e. 2 × (NBP reference rate + 3.5 pp). With a 3.75% reference rate that gives <strong>14.5% a year</strong>.</li></ul>
<p>In the first example (PLN 1,000 for 30 days) the total permitted cost is about {z(L1)}, so PLN 100 is within the limit. If the lender wanted PLN 1,300 back, the calculator would show a warning. Being within the limit does not make a loan cheap, though – even a legal payday loan has an APR hundreds of times higher than a savings deposit.</p>
<h2>Beware the debt spiral</h2>
<p>The most expensive loan is one taken to repay a previous loan. If you are short before payday, check cheaper options first: asking the creditor for a delay, a bank overdraft, help from family. Read what Poland's consumer watchdog warns about in <a href="{G('borrowing-to-repay-a-loan-poland-s-consumer-watchdog-sounds-the-alarm-before')}">Borrowing to repay a loan</a>.</p>'''
        faq=[('Is the calculated APR the same as in my agreement?','It is an approximation. The statutory APR uses the exact dates of all payments, so the figure in your agreement may differ slightly. For comparing offers and judging whether a loan is expensive, the approximation is more than enough.'),
             ('What counts as “how much you repay”?','Everything you pay: principal, interest, commission, arrangement fees, mandatory insurance or add-on services. “How much you receive” is only the amount that actually lands in your account.'),
             ('What if the cost exceeds the limit?','Check the agreement and the information form. Costs above the limit are not owed by law. You can contact the Financial Ombudsman, a local consumer ombudsman, or report the case to UOKiK (Poland\'s competition and consumer protection office).'),
             ('Is a “free first loan” really free?','Sometimes – but only if repaid on time, and often only the first loan. A delay triggers late-payment interest and collection costs. Always check what the second loan costs.')]
        rel=[('borrowing-to-repay-a-loan-poland-s-consumer-watchdog-sounds-the-alarm-before','Borrowing to repay a loan: the watchdog warns'),('how-to-get-out-of-debt-the-snowball-and-avalanche-methods-step-by-step','How to get out of debt step by step'),('emergency-fund-how-much-to-save','Emergency fund – how much to save?')]
        src=[('Consumer Credit Act (Poland, consolidated text, Journal of Laws 2025 item 1362 – in Polish)','https://eli.gov.pl/api/acts/DU/2025/1362/text/T/D20251362L.pdf'),
             ('Anti-usury amendment of 6 October 2022 (Journal of Laws 2022 item 2339 – in Polish)','https://api.sejm.gov.pl/eli/acts/DU/2022/2339/text.pdf'),
             ('NBP – basic interest rates (in Polish)','https://nbp.pl/polityka-pieniezna/decyzje-rpp/podstawowe-stopy-procentowe-nbp/')]
        out.append(dict(slug='loan-cost-apr',title='APR calculator – the real cost of a payday or instalment loan',h1='Loan cost and APR calculator',
            desc='Check the real cost of a payday or instalment loan: APR, daily cost and a comparison with Poland\'s legal limits on loan costs.',
            lead='Enter how much you receive and how much you repay. You will see the APR, the cost of every day of the loan and whether the offer fits within the legal limits.',
            calc=calc_box('cost',form),txt=txt,faq=faq,rel=rel,src=src,emo='💳'))
    # 4. poduszka finansowa
    exp=[('housing','Mieszkanie (czynsz, kredyt, media)' if pl else 'Housing (rent, mortgage, utilities)',1800),('food','Jedzenie i chemia' if pl else 'Food and household',1200),
         ('transport','Transport' if pl else 'Transport',400),('bills','Rachunki, telefon, raty' if pl else 'Bills, phone, loan payments',500),('other','Inne niezbędne (leki, dzieci)' if pl else 'Other essentials (medicine, kids)',300)]
    form=('<div class="f-exp">'+''.join(field(k,l,v,C,'10') for k,l,v in exp)+
          f'<div class="kc-row kc-total"><span>{"Niezbędne wydatki miesięcznie" if pl else "Essential monthly expenses"}</span><b class="kc-sum"></b></div></div>'+
          segm('lvl','Na ile miesięcy?' if pl else 'For how many months?',[('3','3 – stały etat' if pl else '3 – steady job'),('6','6 – standard' if pl else '6 – standard'),('9','9 – B2B, 1 dochód' if pl else '9 – freelance, 1 income')],'6')+
          field('have','Masz już odłożone' if pl else 'Already saved',3000,C,'100')+field('monthly','Ile możesz odkładać miesięcznie?' if pl else 'How much can you save a month?',500,C,'10'))
    ex=4200
    if pl:
        txt=f'''<h2>Czym jest poduszka finansowa?</h2>
<p>To pieniądze odłożone wyłącznie na sytuacje awaryjne: utratę pracy, chorobę, zepsute auto, pilną naprawę w mieszkaniu. Nie służy do kupowania prezentów ani na wakacje – jej zadaniem jest sprawić, żeby nagły wydatek nie skończył się pożyczką.</p>
<h2>Ile miesięcy wybrać?</h2>
<ul><li><strong>3 miesiące</strong> – stabilna umowa o pracę, dwa dochody w domu, brak kredytu.</li>
<li><strong>6 miesięcy</strong> – najczęstsza rekomendacja i dobry punkt wyjścia dla większości osób.</li>
<li><strong>9 miesięcy i więcej</strong> – działalność, umowy B2B lub zlecenia, nieregularne dochody, jedyny dochód w rodzinie, kredyt hipoteczny.</li></ul>
<p>Liczymy tylko <strong>niezbędne</strong> wydatki – te, które trzeba opłacić nawet po utracie dochodu. Restauracje, subskrypcje czy zakupy na przyjemności można w kryzysie wyłączyć.</p>
<h2>Przykład</h2>
<p>Mieszkanie 1800 zł, jedzenie 1200 zł, transport 400 zł, rachunki 500 zł i inne 300 zł dają {z(ex)} niezbędnych wydatków miesięcznie. Poduszka na 6 miesięcy to <strong>{z(ex*6)}</strong>. Mając odłożone 3000 zł i dokładając 500 zł miesięcznie, uzbierasz ją w ok. {round((ex*6-3000)/500)} miesięcy – brzmi długo, ale już pierwszy miesiąc wydatków ({z(ex)}) to ogromna różnica w bezpieczeństwie.</p>
<h2>Gdzie trzymać poduszkę?</h2>
<p>Tam, gdzie jest <strong>bezpieczna i szybko dostępna</strong>: konto oszczędnościowe, krótkie lokaty, obligacje z możliwością szybkiego wykupu. Nie w akcjach ani kryptowalutach – w kryzysie mogą być warte dużo mniej akurat wtedy, gdy potrzebujesz pieniędzy. Dobrze, żeby była w innym banku niż konto codzienne – trudniej ją wtedy „podkradać”.</p>'''
        faq=[('Najpierw poduszka czy spłata długów?','Zacznij od małej poduszki (np. jednego miesiąca wydatków), potem nadpłacaj najdroższe długi, a resztę poduszki buduj po ich spłacie. Bez żadnej rezerwy każdy nagły wydatek kończy się kolejnym długiem.'),
             ('Czy poduszka powinna zarabiać?','Tak, ale bezpieczeństwo i dostępność są ważniejsze niż oprocentowanie. Konto oszczędnościowe lub lokata chronią ją przynajmniej częściowo przed inflacją.'),
             ('Wydałem część poduszki – co teraz?','Do tego właśnie służy. Po kryzysie wróć do regularnych wpłat, zanim wrócisz do innych celów oszczędnościowych.'),
             ('Czy 500+ albo 800+ wliczać do dochodu przy planowaniu?','Przy liczeniu poduszki liczą się wydatki, nie dochody. Ale jeśli Twój budżet opiera się na kilku źródłach, wybierz dłuższy wariant (6–9 miesięcy).')]
        rel=[('poduszka-finansowa','Poduszka finansowa – ile odkładać?'),('jak-zalozyc-konto-oszczednosciowe','Jak założyć konto oszczędnościowe?'),('automatyczne-odkladanie','Jak ustawić automatyczne odkładanie?'),('budzet-miesieczny','Jak ustalić budżet miesięczny?')]
        out.append(dict(slug='poduszka-finansowa',title='Kalkulator poduszki finansowej – ile odłożyć na czarną godzinę',h1='Kalkulator poduszki finansowej',
            desc='Policz, ile powinna wynosić Twoja poduszka finansowa: niezbędne wydatki, 3–9 miesięcy zapasu, ile brakuje i kiedy ją uzbierasz.',
            lead='Wpisz swoje niezbędne wydatki i sprawdź, ile odłożyć na czarną godzinę, na ile miesięcy wystarczą Ci obecne oszczędności i kiedy uzbierasz resztę.',
            calc=calc_box('fund',form),txt=txt,faq=faq,rel=rel,emo='🛟'))
    else:
        txt=f'''<h2>What is an emergency fund?</h2>
<p>Money set aside only for emergencies: losing your job, illness, a broken-down car, an urgent repair at home. It is not for gifts or holidays – its job is to make sure a sudden expense does not end with a loan.</p>
<h2>How many months?</h2>
<ul><li><strong>3 months</strong> – a steady employment contract, two incomes at home, no mortgage.</li>
<li><strong>6 months</strong> – the most common recommendation and a good starting point for most people.</li>
<li><strong>9 months or more</strong> – self-employed, freelance or contract work, irregular income, a single income in the family, a mortgage.</li></ul>
<p>Count only <strong>essential</strong> expenses – the ones you must pay even without income. Eating out, subscriptions or treats can be switched off in a crisis.</p>
<h2>Example</h2>
<p>Housing PLN 1,800, food PLN 1,200, transport PLN 400, bills PLN 500 and other PLN 300 add up to {z(ex)} of essential expenses a month. A 6-month fund is <strong>{z(ex*6)}</strong>. With PLN 3,000 already saved and PLN 500 added each month, you will build it in about {round((ex*6-3000)/500)} months – that sounds long, but even the first month of expenses ({z(ex)}) makes a huge difference to your safety.</p>
<h2>Where to keep it?</h2>
<p>Somewhere <strong>safe and quickly accessible</strong>: a savings account, short-term deposits, bonds that can be redeemed quickly. Not in shares or crypto – in a crisis they may be worth much less exactly when you need the money. Ideally keep it in a different bank from your everyday account – that makes it harder to “borrow” from.</p>'''
        faq=[('Emergency fund or paying off debt first?','Start with a small fund (e.g. one month of expenses), then overpay your most expensive debts, and build the rest of the fund once they are gone. With no reserve at all, every surprise expense ends in more debt.'),
             ('Should the emergency fund earn interest?','Yes, but safety and access matter more than the rate. A savings account or deposit at least partly protects it from inflation.'),
             ('I spent part of my fund – now what?','That is what it is for. After the crisis, return to regular deposits before going back to other savings goals.'),
             ('Should child benefits count as income when planning?','The emergency fund is based on expenses, not income. But if your budget relies on several income sources, choose the longer option (6–9 months).')]
        rel=[('emergency-fund-how-much-to-save','Emergency fund – how much to save?'),('how-do-i-open-a-savings-account-at-my-bank','How do I open a savings account?'),('how-do-i-set-up-automatic-saving','How do I set up automatic saving?'),('how-do-i-set-a-monthly-budget','How do I set a monthly budget?')]
        out.append(dict(slug='emergency-fund',title='Emergency fund calculator – how much to set aside for a rainy day',h1='Emergency fund calculator',
            desc='Work out how big your emergency fund should be: essential expenses, 3–9 months of cover, how much is missing and when you will have it.',
            lead='Enter your essential expenses to see how much to set aside, how many months your current savings would last and when you will have the rest.',
            calc=calc_box('fund',form),txt=txt,faq=faq,rel=rel,emo='🛟'))
    # 5. OKI / IKE / IKZE
    form=(field('start','Masz na start' if pl else 'Starting amount',0,C,'500')+field('monthly','Ile dokładasz miesięcznie?' if pl else 'How much do you add a month?',500,C,'50')+
          field('years','Na jak długo?' if pl else 'For how long?',10,'lat' if pl else 'years','1','1','45')+
          field('rate','Zakładany zysk roczny' if pl else 'Assumed annual return',6,'%','0.1','0','30',hint='to założenie, nie obietnica' if pl else 'an assumption, not a promise')+
          segm('type','W co wkładasz pieniądze?' if pl else 'Where does the money go?',[('eq','Akcje i fundusze' if pl else 'Shares and funds'),('safe','Lokaty i obligacje oszczędnościowe' if pl else 'Deposits and savings bonds')],'eq')+
          segm('lock','Czy mogą czekać do emerytury?' if pl else 'Can it wait until retirement?',[('yes','Tak' if pl else 'Yes'),('no','Nie, mogą być potrzebne' if pl else 'No, I may need it')],'yes')+
          segm('pit','Twój próg PIT' if pl else 'Your income-tax rate',[('12','12%'),('32','32%'),('0','Nie płacę PIT' if pl else 'I pay none')],'12'))
    if pl:
        txt=f'''<h2>Trzy konta, trzy różne ulgi</h2>
<ul><li><strong>OKI</strong> (od 1 stycznia 2027): bez podatku Belki do 100 000 zł średniej wartości konta, w tym najwyżej 25 000 zł w lokatach i obligacjach oszczędnościowych. Od nadwyżki płaci się podatek od wartości: 0,85% w 2027 r. Pieniądze wypłacasz, kiedy chcesz.</li>
<li><strong>IKE</strong>: wpłaty do {z(LIM_IKE)} w 2027 r. Brak podatku od zysku, jeśli wypłacasz po 60. roku życia (albo po 55., gdy masz już uprawnienia emerytalne) i wpłacałeś przez co najmniej 5 lat.</li>
<li><strong>IKZE</strong>: wpłaty do 12 039,60 zł w 2027 r. (18 059,40 zł przy działalności) odliczasz od dochodu, więc zwrot z PIT dostajesz od razu. Przy wypłacie po 65. roku życia płacisz 10% od całej kwoty.</li></ul>
<h2>Przykłady</h2>
<ul><li><strong>500 zł miesięcznie przez 10 lat</strong> w akcjach i funduszach, zysk 6%, próg 12%: zwykłe konto {z(OA['plain'])}, OKI i IKE po {z(OA['oki'])}, IKZE {z(OA['ikze'])}. OKI i IKE dają tyle samo, bo saldo nie przekracza 100 000 zł, a IKZE prawie dorównuje im przy niskim progu.</li>
<li><strong>1000 zł miesięcznie przez 25 lat</strong>, zysk 6%, próg 32%: zwykłe konto {z(OB['plain'])}, OKI {z(OB['oki'])} (podatek od wartości zabiera {z(OB['tax'])}), IKE {z(OB['ike'])}, a IKZE {z(OB['ikze'])} razem ze zwrotami z PIT.</li>
<li><strong>60 000 zł na lokatach przez 5 lat</strong>, 4% rocznie: zwykłe konto {z(OC['plain'])}, OKI {z(OC['oki'])}. Zysk z OKI jest mały, bo zwolnione jest tylko 25 000 zł, a od reszty płaci się podatek od wartości.</li></ul>
<h2>Jak wybrać?</h2>
<ol><li>Najpierw <a href="/kalkulatory/poduszka-finansowa/">poduszka finansowa</a>. Żadna ulga nie zastąpi pieniędzy na czarną godzinę.</li>
<li>Jeśli pieniądze mogą być potrzebne przed emeryturą, zostaje <strong>OKI</strong>.</li>
<li>Jeśli oszczędzasz na emeryturę i płacisz 32% PIT, zacznij od <strong>IKZE</strong>, a potem dokładaj na <strong>IKE</strong>.</li>
<li>Konta można łączyć. Limity są osobne dla każdego z nich.</li></ol>
<h2>Co upraszczamy</h2>
<p>Liczymy stały zysk co miesiąc, bez opłat za prowadzenie konta. Limity i progi z 2027 r. zostają bez zmian przez cały okres. Podatek na OKI od 2028 r. zależy od stóp NBP; przyjmujemy 0,71%, czyli 19% ze stopy 3,75%. Wartość konta w danym roku to średnia z sald miesięcznych (ustawa liczy ją z każdego dnia). Zwroty z PIT dodajemy na koniec, bez ich ponownego inwestowania. Zakładamy też, że spełniasz warunki wypłaty z IKE i IKZE.</p>'''
        faq=[('Czy mogę mieć OKI, IKE i IKZE jednocześnie?','Tak. To osobne konta z osobnymi limitami i jedno nie wyklucza drugiego.'),
             ('Co się stanie, gdy wypłacę IKE lub IKZE wcześniej?','Przy IKE zapłacisz 19% podatku od zysku. Przy zwrocie z IKZE cała wypłacona kwota dolicza się do Twojego dochodu w PIT, co może oznaczać nawet 32% podatku.'),
             ('Czy na OKI mogę kupić zagraniczny ETF?','Możesz, ale zwolnienie obejmuje aktywa w złotych i fundusze spełniające warunki ustawy. Wartość pozostałych aktywów podlega podatkowi od pierwszej złotówki. Ten kalkulator zakłada aktywa objęte zwolnieniem.'),
             ('Dlaczego OKI przegrywa przy dużych kwotach?','Bo od nadwyżki ponad limit płaci się podatek co roku, także wtedy, gdy portfel traci. Przy zysku 6% to i tak mniej niż podatek Belki, ale więcej niż na IKE, gdzie nie ma go wcale.')]
        rel=[('oki-osobiste-konto-inwestycyjne-2027-ile-zaoszczedzisz','OKI od 1 stycznia 2027: ile naprawdę zaoszczędzisz'),('ike-ikze-limit-2026-do-31-grudnia-limity-2027','IKE i IKZE: limit do 31 grudnia i kwoty na 2027'),('procent-skladany','Procent składany: najprostsze wyjaśnienie')]
        out.append(dict(slug='oki-ike-ikze',title='Kalkulator OKI, IKE i IKZE 2027 – które konto się opłaca',h1='Kalkulator OKI, IKE i IKZE',
            desc='Porównaj OKI, IKE, IKZE i zwykłe konto: ile zostanie Ci po podatkach, ile zyskasz na PIT i które konto wybrać. Limity i stawki na 2027 rok.',
            lead='Wpisz, ile odkładasz i na jak długo. Zobaczysz, ile zostanie Ci po podatkach na każdym z kont i które wygrywa w Twojej sytuacji.',
            calc=calc_box('oki',form),txt=txt,faq=faq,rel=rel,src=[('Ustawa o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)','https://eli.gov.pl/api/acts/DU/2026/1098/text/T/D20261098L.pdf'),('Strefa Inwestorów – limity IKE i IKZE na 2027 rok','https://strefainwestorow.pl/emerytura/limity-ike-ikze-2027'),('Rzecznik Finansowy – poradnik IKE i IKZE','https://rf.gov.pl/wp-content/uploads/2024/01/Poradnik-RF-IKE-IKZE.pdf')],emo='🏦'))
    else:
        txt=f'''<h2>Three accounts, three different tax breaks</h2>
<ul><li><strong>OKI</strong> (Poland's Personal Investment Account, from 1 January 2027): no 19% capital gains tax up to PLN 100,000 of average account value, of which at most PLN 25,000 in deposits and savings bonds. The excess is taxed on its value: 0.85% in 2027. You can withdraw any time.</li>
<li><strong>IKE</strong> (Individual Retirement Account): deposits up to {z(LIM_IKE)} in 2027. No tax on gains if you withdraw after age 60 (or 55 with pension rights) and paid in during at least 5 years.</li>
<li><strong>IKZE</strong> (Individual Retirement Security Account): deposits up to PLN 12,039.60 in 2027 (PLN 18,059.40 if self-employed) are deducted from income, so you get an income-tax refund right away. Withdrawals after age 65 are taxed at 10% of the whole amount.</li></ul>
<h2>Examples</h2>
<ul><li><strong>PLN 500 a month for 10 years</strong> in shares and funds, 6% return, 12% tax rate: ordinary account {z(OA['plain'])}, OKI and IKE {z(OA['oki'])} each, IKZE {z(OA['ikze'])}. OKI and IKE come out the same because the balance stays below PLN 100,000, and IKZE almost matches them at the lower tax rate.</li>
<li><strong>PLN 1,000 a month for 25 years</strong>, 6% return, 32% tax rate: ordinary account {z(OB['plain'])}, OKI {z(OB['oki'])} (the asset-value tax takes {z(OB['tax'])}), IKE {z(OB['ike'])} and IKZE {z(OB['ikze'])} including the refunds.</li>
<li><strong>PLN 60,000 in deposits for 5 years</strong> at 4%: ordinary account {z(OC['plain'])}, OKI {z(OC['oki'])}. The OKI gain is small because only PLN 25,000 is exempt and the rest is taxed on its value.</li></ul>
<h2>How to choose</h2>
<ol><li>An <a href="/en/calculators/emergency-fund/">emergency fund</a> first. No tax break replaces money for a rainy day.</li>
<li>If you may need the money before retirement, <strong>OKI</strong> is what remains.</li>
<li>If you are saving for retirement and pay the 32% rate, start with <strong>IKZE</strong>, then add to <strong>IKE</strong>.</li>
<li>You can combine the accounts. Each has its own limit.</li></ol>
<h2>What we simplify</h2>
<p>We assume a steady monthly return and no account fees. The 2027 limits stay unchanged throughout. From 2028 the OKI tax depends on the central bank's rates; we use 0.71%, i.e. 19% of a 3.75% reference rate. The account value for a year is the average of monthly balances (the law uses every day). Income-tax refunds are added at the end without being reinvested. We also assume you meet the IKE and IKZE withdrawal conditions.</p>'''
        faq=[('Can I have OKI, IKE and IKZE at the same time?','Yes. They are separate accounts with separate limits, and one does not exclude another.'),
             ('What if I withdraw from IKE or IKZE early?','With IKE you pay 19% tax on the gain. With IKZE the whole amount is added to your taxable income, which can mean tax of up to 32%.'),
             ('Can I buy a foreign ETF in OKI?','You can, but the exemption covers assets in złoty and funds that meet the conditions in the act. The value of other assets is taxed from the first złoty. This calculator assumes assets covered by the exemption.'),
             ('Why does OKI lose out with large amounts?','Because the excess above the limit is taxed every year, even when the portfolio loses money. At a 6% return that is still less than capital gains tax, but more than in IKE, where there is none.')]
        rel=[('poland-s-new-oki-account-from-1-january-2027-how-much-you-really-save-without',"Poland's new OKI account from 1 January 2027"),('poland-s-ike-and-ikze-use-this-year-s-limit-by-31-december-plus-the-2027-limits','IKE and IKZE: the 2027 limits'),('compound-interest-the-simplest-explanation','Compound interest: the simplest explanation')]
        out.append(dict(slug='oki-ike-ikze',title='OKI, IKE and IKZE calculator 2027 – which Polish account pays off',h1='OKI, IKE and IKZE calculator',
            desc='Compare Poland\'s OKI, IKE, IKZE and an ordinary account: what you keep after tax, your income-tax refund and which account to choose. 2027 limits.',
            lead='Enter how much you save and for how long. See what you keep after tax in each account and which one wins in your situation.',
            calc=calc_box('oki',form),txt=txt,faq=faq,rel=rel,src=[('Act on personal investment accounts (Journal of Laws 2026 item 1098, in Polish)','https://eli.gov.pl/api/acts/DU/2026/1098/text/T/D20261098L.pdf'),('Strefa Inwestorów – IKE and IKZE limits for 2027 (in Polish)','https://strefainwestorow.pl/emerytura/limity-ike-ikze-2027'),('Financial Ombudsman – IKE and IKZE guide (in Polish)','https://rf.gov.pl/wp-content/uploads/2024/01/Poradnik-RF-IKE-IKZE.pdf')],emo='🏦'))
    return out

PAIRS=[('rata-kredytu','loan-payment'),('cel-oszczednosciowy','savings-goal'),('koszt-pozyczki-rrso','loan-cost-apr'),('poduszka-finansowa','emergency-fund'),('oki-ike-ikze','oki-ike-ikze')]
HUB={'pl':('Kalkulatory finansowe','Darmowe kalkulatory finansowe – rata kredytu, oszczędzanie, RRSO, OKI i IKE',
           'Proste, darmowe kalkulatory do domowych finansów: rata kredytu, cel oszczędnościowy, prawdziwy koszt pożyczki (RRSO) i poduszka finansowa. Bez rejestracji, liczą w przeglądarce.',
           'Proste narzędzia do codziennych decyzji o pieniądzach. Każdy kalkulator liczy w Twojej przeglądarce – nic nie wysyłamy – i wyjaśnia wynik na przykładach w złotówkach.'),
     'en':('Money calculators','Free money calculators – loan payment, savings, APR, OKI and IKE',
           'Simple, free household finance calculators: loan payments, savings goals, the real cost of a loan (APR) and an emergency fund. No sign-up, everything runs in your browser.',
           'Simple tools for everyday money decisions. Each calculator runs in your browser – we send nothing anywhere – and explains the result with real-life examples.')}

def build(shell,write,org,BASE,card_cta,L,SITE,AD_CLIENT,AD_SLOT):
    src=open(os.path.join(HERE,'kalk_src.js'),encoding='utf-8').read()
    os.makedirs(os.path.join(SITE,'assets'),exist_ok=True)
    open(os.path.join(SITE,'assets','kalk.js'),'w',encoding='utf-8').write(src)
    v=hashlib.md5(src.encode()).hexdigest()[:8]
    rows=[]
    for lang in ('pl','en'):
        l=L[lang];pl=lang=='pl'
        base='/kalkulatory/' if pl else '/en/calculators/';obase='/en/calculators/' if pl else '/kalkulatory/'
        hub_name,hub_title,hub_desc,hub_lead=HUB[lang]
        P=pages(lang);cards=''
        for i,pg in enumerate(P):
            path=base+pg['slug']+'/';alt=obase+PAIRS[i][1 if pl else 0]+'/'
            cards+=(f'<a class="kc-card" href="{path}"><span class="kc-emo">{pg["emo"]}</span><div><b>{esc(pg["h1"])}</b><p>{esc(pg["lead"])}</p></div></a>')
            G=(lambda s:'/a/'+s+'/') if pl else (lambda s:'/en/a/'+s+'/')
            faq=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in pg['faq'])
            rel=''.join(f'<li><a href="{G(s)}">{esc(t)}</a></li>' for s,t in pg['rel'])
            others=''.join(f'<li><a href="{base}{o["slug"]}/">{o["emo"]} {esc(o["h1"])}</a></li>' for o in P if o is not pg)
            srcs=''
            if pg.get('src'):srcs=f'<h2>{"Źródła" if pl else "Sources"}</h2><ul class="kc-src">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{esc(t)}</a></li>' for t,u in pg['src'])+'</ul>'
            ad=(f'<div class="gad" data-gad><span class="gad-lab">{l["ad"]}</span><ins class="adsbygoogle" style="display:block" data-ad-client="{AD_CLIENT}" '
                f'data-ad-slot="{AD_SLOT}" data-ad-format="auto" data-full-width-responsive="true"></ins></div>')
            disc=('Kalkulator ma charakter poglądowy i edukacyjny. Wyniki są przybliżone i nie stanowią oferty ani porady finansowej.' if pl else
                  'This calculator is for illustration and education. Results are approximate and are not an offer or financial advice.')
            body=(f'<div class="kc-wrap"><div class="rd-crumbs"><a href="/">Money Trackrr</a> › <a href="{base}">{hub_name}</a></div>'
                  f'<h1>{pg["emo"]} {esc(pg["h1"])}</h1><p class="ls-lead">{esc(pg["lead"])}</p>{pg["calc"]}'
                  f'<div class="kc-text">{pg["txt"]}<h2>{"Najczęstsze pytania" if pl else "FAQ"}</h2><div class="kc-faq">{faq}</div>'
                  f'<h2>{"Przeczytaj też" if pl else "Read also"}</h2><ul>{rel}</ul><h2>{"Inne kalkulatory" if pl else "Other calculators"}</h2><ul>{others}</ul>{srcs}'
                  f'<div class="rd-disc">{disc}</div></div>{card_cta(l,"calc")}{ad}</div>')
            ld=[{'@context':'https://schema.org','@type':'WebApplication','name':pg['h1'],'url':BASE+path,'description':pg['desc'],'applicationCategory':'FinanceApplication',
                 'operatingSystem':'Any','inLanguage':lang,'isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'PLN'},'publisher':org()},
                {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in pg['faq']]},
                {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[
                 {'@type':'ListItem','position':1,'name':'Money Trackrr','item':BASE+'/'},{'@type':'ListItem','position':2,'name':hub_name,'item':BASE+base},
                 {'@type':'ListItem','position':3,'name':pg['h1'],'item':BASE+path}]}]
            head=(f'<script defer src="/assets/kalk.js?v={v}"></script>'
                  f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={AD_CLIENT}" crossorigin="anonymous"></script>')
            write(path,shell(lang,f'{pg["title"]} | Money Trackrr',pg['desc'],path,alt,body,ld,None,'website',head,tab=''))
            if pl:rows.append((path,alt))
        body=(f'<div class="ls-wrap"><h1>🧮 {hub_name}</h1><p class="ls-lead">{hub_lead}</p><div class="kc-cards">{cards}</div>{card_cta(l,"calc")}</div>')
        ld={'@context':'https://schema.org','@type':'CollectionPage','name':hub_name,'description':hub_desc,'inLanguage':lang,'url':BASE+base,'publisher':org()}
        write(base,shell(lang,f'{hub_title} | Money Trackrr',hub_desc,base,obase,body,ld,None,'website','',tab=''))
        if pl:rows.insert(0,(base,obase))
    return rows
