"""Ścieżka „Uczę się pieniędzy, chodź ze mną” (v1.9) – wywoływana z pages.py.
/nauka/ + 7 lekcji i /en/learn/ + 7 lekcji. Filmik: wpisz id z YouTube w YT (pusty = brak miejsca na stronie)."""
import html,json
esc=lambda s:html.escape(str(s),quote=True)
YT={1:'',2:'',3:'',4:'',5:'',6:'',7:''}      # np. 1:'dQw4w9WgXcQ' (wersja polska)
YT_EN={1:'',2:'',3:'',4:'',5:'',6:'',7:''}
UPD='2026-12-27'
A=lambda pl,en:(pl,en)
# n, emotka, slug, tytuł, opis, treść, zapamiętaj, kalkulator(typ), zadanie, link do aplikacji, poradnik(slug)
PL=[
(1,'🔍','gdzie-znikaja-pieniadze','Gdzie znikają pieniądze','Dlaczego po dziesięciu dniach nie ma połowy wypłaty i jak to sprawdzić w tydzień.',
'''<p>Masz wypłatę, mija dziesięć dni i nagle połowy nie ma. Na co poszło? Większość osób nie umie odpowiedzieć. To nie lenistwo. Dużą opłatę pamiętasz, bo boli. Kawy, przekąski i dostawy nie pamiętasz, bo każda z osobna jest mała.</p>
<h2>Mała kwota razy trzydzieści</h2>
<p>Weźmy 15 zł dziennie. To jedna kawa i coś słodkiego. Przez miesiąc robi się z tego 450 zł, a przez rok ponad 5400 zł. Nie chodzi o to, żeby z tego rezygnować. Chodzi o to, żebyś wiedział, ile to kosztuje, i sam zdecydował, czy warto.</p>
<h2>Czemu nie wystarczy historia z banku</h2>
<p>Historia konta pokazuje, gdzie zapłaciłeś, ale nie po co. „Sklep, 87 zł” może być obiadem na trzy dni albo chipsami i napojami. Gdy wpisujesz wydatek sam, na chwilę się nad nim zatrzymujesz. I właśnie ta chwila robi różnicę.</p>
<h2>Czego nie robić na początku</h2>
<ul><li>Nie ustawiaj od razu limitów. Najpierw zobacz, jak jest.</li><li>Nie dziel wydatków na trzydzieści kategorii. Pięć wystarczy.</li><li>Nie poddawaj się po jednym opuszczonym dniu. Dopisz z pamięci i idź dalej.</li></ul>''',
'Najpierw zapisujesz, dopiero potem zmieniasz. Bez zapisanych wydatków każdy budżet to zgadywanie.','day','Przez siedem dni zapisuj każdy wydatek, nawet 2 zł. Niczego nie zmieniaj.','Dodaj pierwszy wydatek','pierwsze-kroki-money-trackrr'),
(2,'📅','ile-moge-wydac-do-wyplaty','Ile możesz wydać do wypłaty','Jedno proste działanie, które mówi, ile możesz wydać dziennie, żeby starczyło.',
'''<p>Stan konta oszukuje. Widzisz 2400 zł i czujesz się bezpiecznie, a za trzy dni schodzi czynsz. Dlatego ważniejsza od stanu konta jest inna liczba: ile możesz wydać dziennie.</p>
<h2>Działanie</h2>
<ol><li>Weź to, co masz teraz na koncie.</li><li>Odejmij rachunki, które zejdą przed wypłatą.</li><li>Podziel przez liczbę dni do wypłaty.</li></ol>
<p>Przykład: masz 2400 zł, do wypłaty zejdzie jeszcze 900 zł rachunków i zostało 12 dni. 2400 minus 900 to 1500. Podzielone przez 12 daje 125 zł dziennie.</p>
<h2>Jak z tego korzystać</h2>
<p>To nie jest zakaz. Jeśli dziś wydasz 200 zł, nic się nie stało, tylko jutro limit będzie trochę niższy. Jeśli wydasz 60 zł, reszta przechodzi na następne dni. Sprawdzaj tę liczbę co parę dni, a nie co godzinę.</p>
<h2>Typowy błąd</h2>
<p>Ludzie liczą wypłatę, której jeszcze nie mają. Gdy przelew się spóźni, cały plan się sypie. Licz tylko te pieniądze, które już są na koncie.</p>''',
'Pieniądze na koncie minus rachunki, podzielone przez dni. Ta liczba mówi więcej niż stan konta.','left','Dodaj wypłatę i najbliższe rachunki. Aplikacja będzie liczyć dzienną kwotę za Ciebie.','Dodaj wypłatę','jak-ustawic-wyplate-i-stale-oplaty'),
(3,'🧾','stale-oplaty-i-pierwszy-budzet','Stałe opłaty i pierwszy budżet','Jak ustawić budżet, którego da się trzymać dłużej niż tydzień.',
'''<p>Budżet kojarzy się z odmawianiem sobie wszystkiego. A to po prostu decyzja podjęta wcześniej, na spokojnie, zamiast przy kasie.</p>
<h2>Najpierw to, co i tak zapłacisz</h2>
<p>Czynsz, prąd, telefon, internet, subskrypcje, bilet miesięczny. Spisz je wszystkie razem z dniem płatności. To Twoje stałe opłaty. Resztą naprawdę zarządzasz, więc dopiero ona jest Twoim budżetem.</p>
<p>Przy okazji sprawdź subskrypcje. Najczęściej uciekają te, które kiedyś były darmowym okresem próbnym.</p>
<h2>Potem jeden limit, nie dziesięć</h2>
<p>Popularna zasada 50/30/20 dzieli dochód na potrzeby, przyjemności i oszczędności. Przy 4600 zł to 2300, 1380 i 920 zł. Traktuj ją jak punkt startu, a nie egzamin. Jeśli sam czynsz zjada połowę wypłaty, Twoje proporcje będą inne i to normalne.</p>
<p>Na początek ustaw limit na jedną rzecz, na przykład jedzenie na mieście. Weź to, co wydałeś w zeszłym miesiącu, i odejmij około 10%. Limit o połowę niższy prawie zawsze kończy się porażką.</p>''',
'Zacznij od stałych opłat i jednego limitu. Budżet ma pasować do Twojego życia, a nie odwrotnie.','rule','Wpisz stałe opłaty i ustaw jeden limit na przyszły miesiąc.','Ustaw budżet','zasada-50-30-20'),
(4,'🧗','dlugi-co-splacic-najpierw','Długi: co spłacić najpierw','Dwie metody spłaty, prosty przykład i rzeczy, których nie wolno odkładać.',
'''<p>Przy kilku długach najgorsze jest to, że nie wiadomo, od czego zacząć. Zacznij od kartki: komu, ile, na jaki procent i jaka jest rata.</p>
<h2>Zanim wybierzesz metodę</h2>
<p>Najpierw to, co może szybko zaboleć: czynsz, prąd, gaz i raty, z którymi już się spóźniasz. Od każdego długu płać przynajmniej minimalną ratę. Dopiero to, co zostanie ponad raty, idzie według planu.</p>
<h2>Dwie metody</h2>
<p>Załóżmy, że masz 5000 zł długu na 18% w skali roku i 1500 zł na 8%. Pierwszy kosztuje około 75 zł odsetek miesięcznie, drugi około 10 zł.</p>
<ul><li><strong>Lawina:</strong> nadwyżkę wpłacasz na dług z najwyższym procentem, czyli na te 5000 zł. Płacisz najmniej odsetek.</li>
<li><strong>Kula śniegowa:</strong> najpierw spłacasz najmniejszy, czyli 1500 zł. Kosztuje to trochę więcej, ale szybko masz jeden dług z głowy.</li></ul>
<p>Matematyka jest po stronie lawiny. Jeśli jednak kula śniegowa sprawi, że nie rzucisz planu po miesiącu, będzie dla Ciebie lepsza.</p>
<h2>Czego unikać</h2>
<p>Nowej pożyczki na spłatę starej, jeśli nie znasz jej całkowitego kosztu. Jeśli nie wystarcza Ci na raty, zadzwoń do banku, zanim się spóźnisz. W trudnej sytuacji możesz też skorzystać z nieodpłatnej pomocy prawnej w swoim powiecie albo mieście.</p>''',
'Minimalne raty płacisz wszędzie, a nadwyżkę wrzucasz w jeden dług naraz.','debt','Spisz wszystkie długi z kwotą i procentem i wybierz ten, od którego zaczynasz.','Dodaj raty do stałych opłat','jak-wyjsc-z-dlugow'),
(5,'🛟','poduszka-finansowa-od-zera','Poduszka finansowa od zera','Po co Ci zapas, ile powinien wynosić i jak zacząć od małych kwot.',
'''<p>Pralka psuje się zawsze w najgorszym momencie. Poduszka finansowa to pieniądze, które sprawiają, że popsuta pralka jest kłopotem na jeden dzień, a nie pożyczką na rok.</p>
<h2>Ile to jest „wystarczająco”</h2>
<p>Często mówi się o trzech do sześciu miesięcy wydatków. Ważne: wydatków, a nie zarobków. Jeśli na życie potrzebujesz 2500 zł, trzy miesiące to 7500 zł. Brzmi dużo, więc podziel to na etapy:</p>
<ol><li><strong>1000 zł</strong> na drobne awarie.</li><li><strong>Jeden miesiąc</strong> życia, u nas 2500 zł.</li><li><strong>Trzy miesiące</strong>, u nas 7500 zł.</li></ol>
<h2>Jak zacząć</h2>
<p>Ustaw stały przelew na dzień po wypłacie. Nawet 50 zł tygodniowo daje w rok około 2600 zł. Odkładanie „tego, co zostanie” rzadko działa, bo zwykle nic nie zostaje.</p>
<h2>Gdzie to trzymać</h2>
<p>Tam, gdzie wyjmiesz pieniądze w dzień lub dwa, ale nie widzisz ich na co dzień. Osobne konto oszczędnościowe jest wygodne. Akcje i kryptowaluty się nie nadają, bo mogą spaść dokładnie wtedy, gdy będziesz potrzebować gotówki.</p>''',
'Poduszka nie ma zarabiać. Ma być pod ręką, gdy coś się zepsuje.','cush','Załóż cel „Poduszka” na 1000 zł i pierwszą wpłatę, choćby 20 zł.','Załóż cel','poduszka-finansowa'),
(6,'🏦','konto-oszczednosciowe-czy-lokata','Konto oszczędnościowe czy lokata','Czym się różnią, co zabiera podatek i na co patrzeć w reklamie banku.',
'''<p>Masz już pierwszy zapas. Na zwykłym koncie zazwyczaj nie zarabia nic, więc warto go przenieść.</p>
<h2>Różnica w jednym zdaniu</h2>
<ul><li><strong>Konto oszczędnościowe:</strong> wpłacasz i wypłacasz, kiedy chcesz, ale bank może zmienić procent.</li>
<li><strong>Lokata:</strong> procent jest zwykle stały, ale przy wcześniejszym zerwaniu najczęściej tracisz odsetki.</li></ul>
<p>Na poduszkę lepsze jest konto. Lokata pasuje do pieniędzy, których na pewno nie ruszysz przez kilka miesięcy.</p>
<h2>Ile zostanie naprawdę</h2>
<p>Od odsetek bank odprowadza 19% podatku. Przykład: 5000 zł na 4% przez rok to 200 zł odsetek. Po podatku zostaje 162 zł.</p>
<h2>Co czytać małym drukiem</h2>
<ul><li>Czy wysoki procent nie jest tylko na 2–3 miesiące.</li><li>Do jakiej kwoty obowiązuje.</li><li>Czy dotyczy tylko „nowych środków”, czyli świeżo wpłaconych.</li><li>Ile kosztuje drugi przelew w miesiącu.</li></ul>
<h2>Czy to bezpieczne</h2>
<p>Pieniądze w banku działającym w Polsce chroni Bankowy Fundusz Gwarancyjny, do równowartości 100 000 euro na osobę w jednym banku.</p>''',
'Porównuj to, co zostaje po podatku i po okresie promocji, a nie liczbę z plakatu.','dep','Sprawdź w swoim banku, ile procent ma dziś Twoje konto oszczędnościowe i do kiedy.','Dodaj konto oszczędnościowe','jak-zalozyc-konto-oszczednosciowe'),
(7,'📜','obligacje-skarbowe-pierwsza-lekcja','Obligacje skarbowe: pierwsza lekcja','Komu pożyczasz pieniądze, skąd bierze się zysk i kiedy obligacje mają sens.',
'''<p>Kupując obligację skarbową, pożyczasz pieniądze państwu, a ono oddaje je z odsetkami. Jedna kosztuje 100 zł, więc nie trzeba być bogatym, żeby zacząć.</p>
<h2>Trzy rodzaje, które warto znać na start</h2>
<ul><li><strong>ROR, roczne:</strong> procent zmienia się razem ze stopą NBP. W styczniu 2027 zaczyna od 4,00%.</li>
<li><strong>COI, czteroletnie:</strong> pierwszy rok 4,75%, później inflacja plus 1,50 punktu procentowego.</li>
<li><strong>EDO, dziesięcioletnie:</strong> pierwszy rok 5,35%, później inflacja plus 2 punkty procentowe.</li></ul>
<p>Dwie ostatnie rosną razem z cenami, więc pomagają chronić oszczędności przed inflacją. Gdy inflacja spada, spada też ich oprocentowanie.</p>
<h2>Co z wyjściem wcześniej</h2>
<p>Możesz oddać obligacje przed końcem, ale zapłacisz za to opłatę. Jest podana w liście emisyjnym danej serii. Dlatego nie kupuj ich za poduszkę finansową.</p>
<h2>Kiedy to ma sens</h2>
<ol><li>Nie masz drogich długów.</li><li>Masz poduszkę na koncie.</li><li>Nie potrzebujesz tych pieniędzy przez co najmniej rok.</li></ol>
<p>Odsetki też są objęte 19% podatkiem, chyba że kupujesz w ramach IKE albo IKZE. Od stycznia 2027 dochodzi jeszcze nowe konto OKI, o którym mamy <a href="{oki}">osobny artykuł</a>.</p>''',
'Obligacje są na później, a poduszka na już. Najpierw poduszka.','bond','Nic nie kupuj. Przeczytaj warunki jednej serii i policz, ile dałaby Ci przy Twojej kwocie.','Zobacz swoje cele','obligacje-skarbowe-jak-wybrac')]
EN=[
(1,'🔍','where-does-the-money-go','Where does the money go','Why half your pay is gone after ten days, and how to find out in a week.',
'''<p>Payday comes, ten days go by and suddenly half of it is gone. Where did it go? Most people can’t say. It isn’t laziness. You remember a big bill because it hurts. You don’t remember coffees, snacks and deliveries because each one is small.</p>
<h2>A small amount times thirty</h2>
<p>Take 15 zł a day. That is one coffee and something sweet. Over a month it makes 450 zł, and over a year more than 5,400 zł. You don’t have to give it up. You just need to know what it costs, so you can decide whether it is worth it.</p>
<h2>Why your bank history isn’t enough</h2>
<p>Your account history shows where you paid, not what for. “Shop, 87 zł” could be dinner for three days, or crisps and drinks. When you type an expense in yourself, you stop and think about it for a moment. That moment makes the difference.</p>
<h2>What not to do at the start</h2>
<ul><li>Don’t set limits right away. See how things are first.</li><li>Don’t split spending into thirty categories. Five is enough.</li><li>Don’t give up after one missed day. Fill it in from memory and carry on.</li></ul>''',
'Record first, change later. Without recorded spending, every budget is a guess.','day','For seven days, record every expense, even 2 zł. Don’t change anything.','Add your first expense','pierwsze-kroki-money-trackrr'),
(2,'📅','how-much-can-i-spend-until-payday','How much you can spend until payday','One simple sum that tells you how much a day you can spend and still make it.',
'''<p>Your balance misleads you. You see 2,400 zł and feel safe, but rent goes out in three days. That is why another number matters more: how much you can spend a day.</p>
<h2>The sum</h2>
<ol><li>Take what you have in your account now.</li><li>Subtract the bills that will go out before payday.</li><li>Divide by the number of days until payday.</li></ol>
<p>Example: you have 2,400 zł, 900 zł of bills are still to go and there are 12 days left. 2,400 minus 900 is 1,500. Divided by 12, that is 125 zł a day.</p>
<h2>How to use it</h2>
<p>It isn’t a ban. If you spend 200 zł today, nothing terrible happens, tomorrow’s limit is just a little lower. If you spend 60 zł, the rest moves on to the next days. Check the number every few days, not every hour.</p>
<h2>A common mistake</h2>
<p>People count pay they don’t have yet. When the transfer is late, the whole plan falls apart. Only count money that is already in your account.</p>''',
'Money in the account minus bills, divided by days. That number says more than your balance.','left','Add your payday and the next bills. The app will work out the daily amount for you.','Add your payday','jak-ustawic-wyplate-i-stale-oplaty'),
(3,'🧾','bills-and-your-first-budget','Bills and your first budget','How to set a budget you can keep for longer than a week.',
'''<p>A budget sounds like saying no to everything. Really it is a decision made earlier and calmly, instead of at the till.</p>
<h2>First, what you will pay anyway</h2>
<p>Rent, electricity, phone, internet, subscriptions, a travel pass. Write them all down with the payment day. Those are your fixed bills. You actually manage only the rest, so the rest is your budget.</p>
<p>Check your subscriptions while you are at it. The ones that slip by most often started as a free trial.</p>
<h2>Then one limit, not ten</h2>
<p>The popular 50/30/20 rule splits income into needs, wants and savings. With 4,600 zł that is 2,300, 1,380 and 920 zł. Treat it as a starting point, not an exam. If rent alone takes half your pay, your split will be different, and that is normal.</p>
<p>To begin with, set a limit for one thing, such as eating out. Take what you spent last month and knock off about 10%. A limit cut in half almost always fails.</p>''',
'Start with fixed bills and one limit. A budget should fit your life, not the other way round.','rule','Enter your fixed bills and set one limit for next month.','Set a budget','zasada-50-30-20'),
(4,'🧗','which-debt-to-pay-first','Which debt to pay off first','Two ways to pay debts off, a simple example and what must not wait.',
'''<p>With several debts, the worst part is not knowing where to start. Start with a sheet of paper: who you owe, how much, at what rate and what the instalment is.</p>
<h2>Before you pick a method</h2>
<p>First deal with what can hurt quickly: rent, electricity, gas and instalments you are already late with. Pay at least the minimum on every debt. Only what is left over goes to the plan.</p>
<h2>Two methods</h2>
<p>Say you owe 5,000 zł at 18% a year and 1,500 zł at 8%. The first costs about 75 zł in interest a month, the second about 10 zł.</p>
<ul><li><strong>Avalanche:</strong> the extra money goes to the debt with the highest rate, the 5,000 zł one. You pay the least interest.</li>
<li><strong>Snowball:</strong> you pay off the smallest one first, the 1,500 zł. It costs a little more, but one debt is soon gone.</li></ul>
<p>The maths favours the avalanche. But if the snowball keeps you from quitting after a month, it is the better one for you.</p>
<h2>What to avoid</h2>
<p>A new loan to pay off an old one, if you don’t know its total cost. If you can’t cover the instalments, call the bank before you are late. In a difficult situation in Poland you can also use free legal aid in your county or city.</p>''',
'Pay the minimum everywhere and put the extra into one debt at a time.','debt','Write down all your debts with the amount and rate, and pick the one you start with.','Add instalments to your bills','jak-wyjsc-z-dlugow'),
(5,'🛟','emergency-fund-from-zero','An emergency fund from zero','Why you need a buffer, how big it should be and how to start small.',
'''<p>The washing machine always breaks at the worst moment. An emergency fund is money that makes it a problem for a day instead of a loan for a year.</p>
<h2>How much is “enough”</h2>
<p>People often say three to six months of spending. Note: spending, not income. If you need 2,500 zł to live, three months is 7,500 zł. That sounds like a lot, so split it into stages:</p>
<ol><li><strong>1,000 zł</strong> for small breakdowns.</li><li><strong>One month</strong> of living costs, 2,500 zł here.</li><li><strong>Three months</strong>, 7,500 zł here.</li></ol>
<h2>How to start</h2>
<p>Set up a standing transfer for the day after payday. Even 50 zł a week makes about 2,600 zł in a year. Saving “whatever is left” rarely works, because usually nothing is.</p>
<h2>Where to keep it</h2>
<p>Somewhere you can get it out within a day or two but don’t see it every day. A separate savings account works well. Shares and crypto don’t, because they can fall exactly when you need the cash.</p>''',
'An emergency fund isn’t there to earn. It is there to be at hand when something breaks.','cush','Create an “Emergency fund” goal of 1,000 zł and make the first deposit, even 20 zł.','Create a goal','poduszka-finansowa'),
(6,'🏦','savings-account-or-term-deposit','Savings account or term deposit','How they differ, what tax takes and what to look for in a bank’s advert.',
'''<p>You have your first buffer. In an ordinary account it usually earns nothing, so it is worth moving.</p>
<h2>The difference in one sentence</h2>
<ul><li><strong>Savings account:</strong> pay in and take out whenever you like, but the bank can change the rate.</li>
<li><strong>Term deposit:</strong> the rate is usually fixed, but if you break it early you most often lose the interest.</li></ul>
<p>A savings account is better for an emergency fund. A deposit suits money you definitely won’t touch for a few months.</p>
<h2>What you really keep</h2>
<p>In Poland the bank takes 19% tax from the interest. Example: 5,000 zł at 4% for a year gives 200 zł. After tax you keep 162 zł.</p>
<h2>What to read in the small print</h2>
<ul><li>Whether the high rate lasts only 2–3 months.</li><li>Up to what amount it applies.</li><li>Whether it covers only “new money”, meaning freshly paid in.</li><li>What a second transfer in a month costs.</li></ul>
<h2>Is it safe</h2>
<p>Money in a bank operating in Poland is protected by the Bank Guarantee Fund (BFG), up to the equivalent of 100,000 euros per person in one bank.</p>''',
'Compare what is left after tax and after the promotion ends, not the number on the poster.','dep','Check in your bank what your savings account pays today and until when.','Add a savings account','jak-zalozyc-konto-oszczednosciowe'),
(7,'📜','treasury-bonds-first-lesson','Treasury bonds: the first lesson','Who you lend money to, where the gain comes from and when bonds make sense.',
'''<p>When you buy a Polish treasury savings bond, you lend money to the state and it pays you back with interest. One costs 100 zł, so you don’t need to be rich to start.</p>
<h2>Three types worth knowing first</h2>
<ul><li><strong>ROR, one year:</strong> the rate moves with the central bank (NBP) rate. In January 2027 it starts at 4.00%.</li>
<li><strong>COI, four years:</strong> 4.75% in the first year, then inflation plus 1.50 percentage points.</li>
<li><strong>EDO, ten years:</strong> 5.35% in the first year, then inflation plus 2 percentage points.</li></ul>
<p>The last two follow prices, so they help protect savings from inflation. When inflation falls, their rate falls too.</p>
<h2>Getting out early</h2>
<p>You can give bonds back before the end, but you pay a fee. It is stated in the issue letter for each series. That is why you shouldn’t buy them with your emergency fund.</p>
<h2>When it makes sense</h2>
<ol><li>You have no expensive debts.</li><li>You have an emergency fund in an account.</li><li>You won’t need this money for at least a year.</li></ol>
<p>The interest is also taxed at 19%, unless you buy through an IKE or IKZE account. From January 2027 there is also the new OKI account, which we cover in <a href="{oki}">a separate article</a>.</p>''',
'Bonds are for later, the emergency fund is for now. Emergency fund first.','bond','Don’t buy anything. Read the terms of one series and work out what it would give on your amount.','See your goals','obligacje-skarbowe-jak-wybrac')]
U=dict(
pl=dict(base='/nauka/',hub='Uczę się pieniędzy, chodź ze mną',lead='Siedem krótkich lekcji, od „gdzie to wszystko zniknęło” do pierwszych obligacji. Każda ma prosty przykład, mały kalkulator i jedno zadanie.',
 desc='Darmowa ścieżka nauki o pieniądzach: 7 krótkich lekcji po ludzku. Wydatki, budżet, długi, poduszka finansowa, konto oszczędnościowe i obligacje skarbowe.',
 who='Nie jestem doradcą finansowym. Sam się tego uczę i zapisuję to prostym językiem, a liczby sprawdzam w źródłach. Jeśli znajdziesz błąd, <a href="/kontakt/">napisz</a>, poprawię.',
 les='Lekcja',of='z',keep='Zapamiętaj',task='Zadanie',done='Zrobione',undo='Zrobione ✓ (cofnij)',nxt='Następna lekcja',prev='Poprzednia',all='Wszystkie lekcje',more='Chcesz więcej? Dłuższy poradnik',calc='Policz to u siebie',start='Zacznij od lekcji 1',cont='Dalej: lekcja',fin='Masz za sobą całą ścieżkę 🎉',min='min czytania',watch='Obejrzyj lekcję',yt='Po kliknięciu film ładuje się z YouTube.',crumb='Ścieżka nauki',order='Lekcje idą po kolei, ale możesz zacząć od tej, która jest Ci teraz potrzebna.',how='Jak to działa',ht='Przeczytaj lekcję, policz swój przykład, zrób zadanie i kliknij „Zrobione”. Postęp zapisuje się tylko na Twoim urządzeniu.',edu='To materiał do nauki, a nie porada inwestycyjna. Aktualizacja: 27 grudnia 2026.'),
en=dict(base='/en/learn/',hub='I’m learning about money, come along',lead='Seven short lessons, from “where did it all go” to your first bonds. Each has a simple example, a small calculator and one task.',
 desc='A free path to learning about money: 7 short lessons in plain language. Spending, budgets, debt, an emergency fund, savings accounts and Polish treasury bonds.',
 who='I’m not a financial adviser. I’m learning this myself and writing it down in plain language, and I check the numbers against sources. If you find a mistake, <a href="/en/contact/">write to me</a> and I’ll fix it.',
 les='Lesson',of='of',keep='Remember',task='Task',done='Done',undo='Done ✓ (undo)',nxt='Next lesson',prev='Previous',all='All lessons',more='Want more? A longer guide',calc='Try it with your numbers',start='Start with lesson 1',cont='Next: lesson',fin='You have finished the whole path 🎉',min='min read',watch='Watch the lesson',yt='The video loads from YouTube after you click.',crumb='Learning path',order='The lessons go in order, but you can start with the one you need now.',how='How it works',ht='Read a lesson, work out your own example, do the task and click “Done”. Your progress is saved only on your device.',edu='This is learning material, not investment advice. Updated: 27 December 2026.'))
C=dict(pl=dict(day=[('Ile wydajesz dziennie na drobiazgi',15)],left=[('Masz na koncie',2400),('Rachunki do wypłaty',900),('Dni do wypłaty',12)],rule=[('Dochód miesięczny',4600)],debt=[('Kwota długu',5000),('Oprocentowanie roczne (%)',18)],cush=[('Ile potrzebujesz miesięcznie na życie',2500),('Ile odkładasz miesięcznie',200)],dep=[('Kwota',5000),('Oprocentowanie roczne (%)',4)],bond=[('Kwota',1000),('Oprocentowanie w pierwszym roku (%)',4.75)]),
en=dict(day=[('Small spending per day',15)],left=[('In your account',2400),('Bills before payday',900),('Days until payday',12)],rule=[('Monthly income',4600)],debt=[('Amount owed',5000),('Yearly rate (%)',18)],cush=[('What you need to live per month',2500),('What you save per month',200)],dep=[('Amount',5000),('Yearly rate (%)',4)],bond=[('Amount',1000),('First-year rate (%)',4.75)]))
JS='''<script>(function(){var EN=document.documentElement.lang==='en',K='mt_lessons_v1',D={},cur='zł';try{D=JSON.parse(localStorage.getItem(K)||'{}')||{};var s=JSON.parse(localStorage.getItem('mt_settings_v1')||'{}');cur={EUR:'€',USD:'$'}[s.currency]||'zł';}catch(e){}
var L=function(p,e){return EN?e:p},m=function(v){var t=v.toLocaleString(EN?'en-GB':'pl-PL',{minimumFractionDigits:v%1?2:0,maximumFractionDigits:2,useGrouping:'always'});return '<b>'+(cur==='zł'?t+' zł':cur+t)+'</b>'};
var F={day:function(a){return L('W miesiąc to ','That is ')+m(a[0]*30)+L(', a w rok ',' a month and ')+m(a[0]*365)+L('.',' a year.')},
left:function(a){var r=a[0]-a[1];if(!(a[2]>=1))return L('Wpisz liczbę dni.','Enter the number of days.');return r<=0?L('Rachunki są wyższe niż to, co masz. Brakuje ','The bills are higher than what you have. You are short of ')+m(-r)+'.':L('Możesz wydać ok. ','You can spend about ')+m(Math.floor(r/a[2]))+L(' dziennie.',' a day.')},
rule:function(a){return L('Potrzeby ','Needs ')+m(a[0]*.5)+L(', przyjemności ',', wants ')+m(a[0]*.3)+L(', oszczędności ',', savings ')+m(a[0]*.2)+'.'},
debt:function(a){return L('Sam ten dług kosztuje teraz ok. ','This debt alone now costs about ')+m(Math.round(a[0]*a[1]/12)/100)+L(' odsetek miesięcznie.',' in interest a month.')},
cush:function(a){var t=a[0]*3,n=a[1]>0?Math.ceil(t/a[1]):0;return L('Miesiąc spokoju to ','One month of calm is ')+m(a[0])+L(', a trzy miesiące ',', three months is ')+m(t)+'.'+(n?L(' Przy tym tempie uzbierasz trzy miesiące w ok. ',' At this pace you will have three months in about ')+'<b>'+n+L(' mies.',' months')+'</b>'+(EN?'.':''):'')},
dep:function(a){var g=a[0]*a[1]/100;return L('Odsetki za rok: ','Interest for a year: ')+m(Math.round(g*100)/100)+L(', a po 19% podatku zostaje ',', and after 19% tax you keep ')+m(Math.round(g*81)/100)+'.'},
bond:function(a){var n=Math.floor(a[0]/100),g=n*a[1];return n?'<b>'+n+'</b> '+L('szt. po 100 zł. Odsetki za pierwszy rok: ','bonds at 100 zł each. First-year interest: ')+m(Math.round(g*100)/100)+L(', a po 19% podatku ok. ',', after 19% tax about ')+m(Math.round(g*81)/100)+'.':L('Jedna obligacja kosztuje 100 zł.','One bond costs 100 zł.')}};
document.querySelectorAll('[data-lc]').forEach(function(c){var i=c.querySelectorAll('input'),o=c.querySelector('output'),d=function(){var a=[].map.call(i,function(x){return Math.max(0,parseFloat(String(x.value).replace(',','.'))||0)});o.innerHTML=F[c.dataset.lc](a)};if(c.dataset.lc==='bond')cur='zł';c.addEventListener('input',d);d()});
function save(){try{localStorage.setItem(K,JSON.stringify(D))}catch(e){}}
function draw(){var n=0,T=7,f=0;for(var i=1;i<=T;i++){if(D[i])n++;else if(!f)f=i}
document.querySelectorAll('[data-ln]').forEach(function(a){a.classList.toggle('ok',!!D[a.dataset.ln]);var e=a.querySelector('i');if(e)e.textContent=D[a.dataset.ln]?'✓':a.dataset.ln});
document.querySelectorAll('.ls-bar i').forEach(function(b){b.style.width=n/T*100+'%'});document.querySelectorAll('.ls-n').forEach(function(b){b.textContent=n+' / '+T});
var d=document.querySelector('.ls-done');if(d){var k=!!D[d.dataset.l];d.classList.toggle('on',k);d.textContent=k?d.dataset.u:d.dataset.d+' ✓'}
var g=document.querySelector('.ls-go');if(g){if(!f)g.textContent=g.dataset.fin;else if(n){g.textContent=g.dataset.c+' '+f+' →';g.href=document.querySelector('[data-ln="'+f+'"]').href}}}
var b=document.querySelector('.ls-done');if(b)b.onclick=function(){var k=b.dataset.l;if(D[k])delete D[k];else D[k]=Date.now();save();draw()};
document.querySelectorAll('.ls-v').forEach(function(v){v.onclick=function(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.yt+'?autoplay=1';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=v.textContent;v.replaceWith(f)}});draw()})();</script>'''
def data():
    """dla aplikacji: [emotka, tytuł PL, tytuł EN, slug PL, slug EN]"""
    return [[p[1],p[3],e[3],p[2],e[2]] for p,e in zip(PL,EN)]
def build(shell,write,org,BASE,L,arts):
    import re
    by={a['slug']:a for a in arts};urls=[]
    for lang,LS,OT in(('pl',PL,EN),('en',EN,PL)):
        u=U[lang];o=U['en' if lang=='pl' else 'pl'];en=lang=='en'
        G=lambda s:f'/en/a/{by[s]["slugEn"]}/' if en else f'/a/{s}/'
        mins=lambda b:max(1,round(len(re.sub('<[^>]+>',' ',b).split())/170))
        lst=lambda cur=0:'<div class="ls-l">'+''.join(f'<a href="{u["base"]}{x[2]}/" data-ln="{x[0]}"{" aria-current=page" if x[0]==cur else ""}><i>{x[0]}</i><span><b>{x[1]} {esc(x[3])}</b><small>{esc(x[4])}</small></span></a>' for x in LS)+'</div>'
        bar=f'<div class="ls-p"><div class="ls-bar"><i></i></div><span class="ls-n">0 / 7</span></div>'
        h=(f'<div class="about ls"><h1>{u["hub"]}</h1><p class="lead">{u["lead"]}</p><p><a class="lp-btn ls-go" data-c="{u["cont"]}" data-fin="{esc(u["fin"])}" href="{u["base"]}{LS[0][2]}/">{u["start"]} →</a></p>{bar}{lst()}'
           f'<h2>{u["how"]}</h2><p>{u["ht"]} {u["order"]}</p><p>{u["who"]}</p><p class="cmp-n">{u["edu"]}</p></div>{JS}')
        ld=[{'@context':'https://schema.org','@type':'ItemList','name':u['hub'],'description':u['desc'],'numberOfItems':7,'itemListElement':[{'@type':'ListItem','position':x[0],'name':x[3],'url':BASE+u['base']+x[2]+'/'} for x in LS]}]
        write(u['base'],shell(lang,f'{u["hub"]}: '+('7 krótkich lekcji' if not en else '7 short lessons')+' | Money Trackrr',u['desc'],u['base'],o['base'],h,ld,BASE+'/icons/icon-512.png',tab='guides'))
        urls.append((u['base'],o['base'],lang))
        for k,x in enumerate(LS):
            n,ic,slug,t,d,b,keep,c,task,go,gd=x;path=u['base']+slug+'/';alt=o['base']+OT[k][2]+'/';yt=(YT_EN if en else YT)[n]
            b=b.replace('{oki}',G('oki-osobiste-konto-inwestycyjne-2027-ile-zaoszczedzisz'))
            vid=f'<button type="button" class="ls-v" data-yt="{yt}" style="background-image:url(https://i.ytimg.com/vi/{yt}/hqdefault.jpg)"><span>▶ {u["watch"]}</span></button><p class="cmp-n">{u["yt"]}</p>' if yt else ''
            calc=f'<section class="ls-c" data-lc="{c}"><h2>{u["calc"]}</h2><div>'+''.join(f'<label>{esc(q)}<input type="text" inputmode="decimal" value="{str(v).replace(".",",") if not en else v}"></label>' for q,v in C[lang][c])+'</div><output aria-live="polite"></output></section>'
            nav=(f'<a href="{u["base"]}{LS[k-1][2]}/">← {u["prev"]}</a>' if k else f'<a href="{u["base"]}">← {u["all"]}</a>')+(f'<a class="nx" href="{u["base"]}{LS[k+1][2]}/"><small>{u["nxt"]}</small>{LS[k+1][1]} {esc(LS[k+1][3])} →</a>' if k<6 else f'<a class="nx" href="{u["base"]}">{u["all"]} →</a>')
            h=(f'<div class="about ls"><p class="ls-k"><a href="{u["base"]}">{u["hub"]}</a> · {u["les"]} {n} {u["of"]} 7 · {mins(b)} {u["min"]}</p>{bar}<h1>{ic} {esc(t)}</h1><p class="lead">{esc(d)}</p>{vid}{b}{calc}'
               f'<div class="ls-b"><b>💡 {u["keep"]}</b><p>{esc(keep)}</p></div><div class="ls-b ls-t"><b>🎯 {u["task"]}</b><p>{esc(task)}</p><p class="ls-a"><a class="lp-btn" href="/?ref=lekcja{n}#tracker">{esc(go)} →</a><button type="button" class="ls-done" data-l="{n}" data-d="{u["done"]}" data-u="{esc(u["undo"])}">{u["done"]} ✓</button></p></div>'
               f'<nav class="ls-nav">{nav}</nav><p>{u["more"]}: <a href="{G(gd)}">{esc(by[gd]["titleEn"] if en else by[gd]["title"])}</a></p><p class="cmp-n">{u["who"]} {u["edu"]}</p></div>{JS}')
            ld=[{'@context':'https://schema.org','@type':'LearningResource','name':t,'description':d,'url':BASE+path,'inLanguage':lang,'learningResourceType':'Lesson','isAccessibleForFree':True,'dateModified':UPD,'publisher':org(),'isPartOf':{'@type':'CreativeWork','name':u['hub'],'url':BASE+u['base']}},
                {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':u['crumb'],'item':BASE+u['base']},{'@type':'ListItem','position':2,'name':t,'item':BASE+path}]}]
            write(path,shell(lang,f'{t} – {u["les"].lower()} {n} | Money Trackrr',d,path,alt,h,ld,BASE+'/icons/icon-512.png',tab='guides'));urls.append((path,alt,lang))
    return urls
