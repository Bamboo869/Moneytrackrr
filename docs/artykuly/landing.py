"""Podstrona „Aplikacja do budżetu domowego bez logowania” (v1.8.3) – wywoływana z pages.py.
Tworzy /aplikacja-do-budzetu-domowego/ i /en/budget-app-no-login/ (bez reklam). Zwraca (pl, en) do mapy strony."""
import html
esc=lambda s:html.escape(str(s),quote=True)
PL,EN='/aplikacja-do-budzetu-domowego/','/en/budget-app-no-login/'
T={
'pl':dict(title='Darmowa aplikacja do budżetu domowego bez logowania',
 desc='Budżet domowy bez konta, bez podawania maila i bez podpinania banku. Działa w przeglądarce na telefonie i komputerze, także offline. Za darmo.',
 h1='Aplikacja do budżetu domowego bez logowania',
 lead='Otwierasz stronę, wpisujesz pierwszy wydatek i gotowe. Bez zakładania konta, bez maila i bez podpinania banku. Za darmo, na telefonie i na komputerze.',
 btn='Wpisz pierwszy wydatek',crumb='Aplikacja do budżetu',
 body='''<h2>Jak zacząć</h2>
<ol><li><strong>Wpisz jedną kwotę.</strong> Na przykład 24,50 zł za zakupy. Wybierasz kategorię i zapisujesz.</li>
<li><strong>Dodawaj wydatki tak, jak o nich mówisz.</strong> Wpisujesz „kebab 32”, a aplikacja rozpozna kwotę i podpowie kategorię.</li>
<li><strong>Dodaj wypłatę i rachunki.</strong> Zobaczysz, przy jakich wydatkach dziennie kasa starczy do wypłaty.</li></ol>
<div class="lp-img"><img src="/img/t_start_pl.jpg" width="997" height="1100" alt="Pierwszy ekran Money Trackrr: wpisanie kwoty 24,50 zł i wybór kategorii" loading="lazy"><img src="/img/t_quick_pl.jpg" width="972" height="730" alt="Szybkie dodawanie wydatku: wpis „kebab 32” z rozpoznaną kwotą i kategorią" loading="lazy"></div>
<h2>Co znaczy „bez logowania”</h2>
<ul><li><strong>Nie zakładasz konta.</strong> Nie podajesz maila, telefonu ani hasła.</li>
<li><strong>Nie podpinasz banku.</strong> Nikt nie dostaje dostępu do Twojego rachunku.</li>
<li><strong>Budżet zostaje u Ciebie.</strong> Wpisy zapisują się w Twojej przeglądarce, a nie na naszym serwerze.</li></ul>
<p><strong>Druga strona medalu:</strong> bez konta nie ma automatycznej synchronizacji. Jeśli wyczyścisz dane przeglądarki, stracisz też wpisy, dlatego od czasu do czasu <a href="{backup}">zapisz kopię do pliku</a>. Tym samym plikiem przeniesiesz budżet na inne urządzenie.</p>
<h2>Aplikacja czy arkusz w Excelu?</h2>
<p>Dobry arkusz daje największą swobodę i jeśli go lubisz, zostań przy nim. Aplikacja wygrywa wtedy, gdy chcesz wpisać wydatek w sklepie, jedną ręką, i nie budować formuł.</p>
<ul><li><strong>Wydatek na telefonie:</strong> kwota i nazwa, bez szukania właściwej komórki.</li>
<li><strong>Stałe opłaty:</strong> wpisujesz raz, a aplikacja pamięta o nich co miesiąc.</li>
<li><strong>Kalendarz, budżety i wykresy:</strong> są gotowe od razu.</li>
<li><strong>Excel lepiej</strong> sprawdzi się przy własnych, nietypowych wyliczeniach.</li></ul>
<h2>Dla kogo to jest</h2>
<p>Dla kogoś, kto chce wiedzieć, na co idą pieniądze, i nie ma ochoty na naukę kolejnego programu. Do codziennego użytku wystarczy dodawanie wydatków. <a href="{limits}">Budżety, cele i stałe opłaty</a> możesz dołożyć później.</p>
<p>Porównanie z YNAB, Spendee i Wallet znajdziesz na stronie <a href="/o-nas/#porownanie">O nas</a>.</p>''',
 faqh='Najczęstsze pytania',faq=[
 ('Czy aplikacja jest naprawdę darmowa?','Tak. Nie ma wersji płatnej ani okresu próbnego, a w samym narzędziu nie ma reklam. Projekt utrzymują reklamy w artykułach i dobrowolne wsparcie.'),
 ('Czy muszę coś instalować?','Nie. Wystarczy przeglądarka. Jeśli chcesz mieć ikonę na ekranie telefonu lub komputera, możesz dodać Money Trackrr jak zwykłą aplikację.'),
 ('Czy działa bez internetu?','Tak, po pierwszym otwarciu. Internetu wymagają tylko dodatki, na przykład aktualne kursy walut i zdjęcia w artykułach.'),
 ('Czy mogę wgrać historię z banku?','Tak. Pobierz historię operacji z banku jako plik CSV i wgraj ją w aplikacji. Plik jest odczytywany na Twoim urządzeniu.'),
 ('Co się stanie, gdy zmienię telefon?','Zapisz kopię do pliku na starym telefonie i wczytaj ją na nowym. Bez kopii wpisów nie da się odzyskać, bo nie mamy ich u siebie.')],
 relh='Przydatne na start',rel=['pierwsze-kroki-money-trackrr','jak-zainstalowac-aplikacje','budzet-miesieczny','zasada-50-30-20']),
'en':dict(title='Free budget app with no login or sign-up',
 desc='A household budget with no account, no email and no bank connection. Works in your browser on phone and computer, offline too. Free.',
 h1='A budget app with no login',
 lead='Open the page, type in your first expense and you are done. No account, no email, no bank connection. Free, on your phone and computer.',
 btn='Add your first expense',crumb='Budget app',
 body='''<h2>How to start</h2>
<ol><li><strong>Type in one amount.</strong> Say 24.50 for groceries. Pick a category and save.</li>
<li><strong>Add expenses the way you would say them.</strong> Type “pizza 32” and the app picks out the amount and suggests a category.</li>
<li><strong>Add your pay and bills.</strong> You will see how much a day you can spend and still make it to payday.</li></ol>
<div class="lp-img"><img src="/img/t_start_en.jpg" width="{sw}" height="{sh}" alt="The first Money Trackrr screen: typing in an amount and picking a category" loading="lazy"><img src="/img/t_quick_en.jpg" width="{qw}" height="{qh}" alt="Quick entry: the app recognises the amount and suggests a category" loading="lazy"></div>
<h2>What “no login” means</h2>
<ul><li><strong>You don’t create an account.</strong> No email, phone number or password.</li>
<li><strong>You don’t connect your bank.</strong> Nobody gets access to your account.</li>
<li><strong>Your budget stays with you.</strong> Entries are saved in your browser, not on our server.</li></ul>
<p><strong>The trade-off:</strong> without an account there is no automatic sync. Clearing your browser data also deletes your entries, so <a href="{backup}">save a backup file</a> now and then. The same file moves your budget to another device.</p>
<h2>App or Excel spreadsheet?</h2>
<p>A good spreadsheet gives you the most freedom, and if you like yours, keep it. An app wins when you want to log an expense in the shop, one-handed, without building formulas.</p>
<ul><li><strong>Expenses on your phone:</strong> an amount and a name, with no hunting for the right cell.</li>
<li><strong>Recurring bills:</strong> enter them once and the app remembers them every month.</li>
<li><strong>Calendar, budgets and charts:</strong> ready from the start.</li>
<li><strong>Excel is better</strong> for your own unusual calculations.</li></ul>
<h2>Who it is for</h2>
<p>Anyone who wants to know where the money goes and doesn’t feel like learning another program. Adding expenses is enough for everyday use. You can add <a href="{limits}">budgets, goals and recurring bills</a> later.</p>
<p>You will find a comparison with YNAB, Spendee and Wallet on the <a href="/en/about/#comparison">About us</a> page.</p>''',
 faqh='FAQ',faq=[
 ('Is the app really free?','Yes. There is no paid version or trial, and the tool itself has no ads. The project is supported by ads in articles and voluntary donations.'),
 ('Do I need to install anything?','No, a browser is enough. If you want an icon on your phone or computer, you can add Money Trackrr like a regular app.'),
 ('Does it work offline?','Yes, after you open it once. Only extras need the internet, such as current exchange rates and article photos.'),
 ('Can I import my bank history?','Yes. Download your transaction history from your bank as a CSV file and upload it in the app. The file is read on your device.'),
 ('What happens when I change phones?','Save a backup file on the old phone and load it on the new one. Without a backup the entries cannot be recovered, because we don’t have them.')],
 relh='Useful to start with',rel=['pierwsze-kroki-money-trackrr','jak-zainstalowac-aplikacje','budzet-miesieczny','zasada-50-30-20'])}

def build(shell,write,org,BASE,card_cta,L,A,SITE):
    from PIL import Image
    import os
    by={a['slug']:a for a in A}
    size=lambda n:Image.open(os.path.join(SITE,'img',n)).size
    (sw,sh),(qw,qh)=size('t_start_en.jpg'),size('t_quick_en.jpg')
    for lang in('pl','en'):
        t=T[lang];en=lang=='en';path,alt=(EN,PL) if en else (PL,EN)
        G=lambda s:f'/en/a/{by[s]["slugEn"]}/' if en else f'/a/{s}/'
        body=t['body'].replace('{backup}',G('kopia-zapasowa-telefon')).replace('{limits}',G('budzety-cele-stale-oplaty'))
        for k,v in(('sw',sw),('sh',sh),('qw',qw),('qh',qh)):body=body.replace('{'+k+'}',str(v))
        faq=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in t['faq'])
        rel=''.join(f'<li><a href="{G(s)}">{esc(by[s]["titleEn"] if en else by[s]["title"])}</a></li>' for s in t['rel'])
        h=(f'<div class="about lp"><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p><p><a class="lp-btn" href="/?ref=start#tracker">{t["btn"]} →</a></p>{body}'
           f'<h2>{t["faqh"]}</h2><div class="kc-faq">{faq}</div><h2>{t["relh"]}</h2><ul>{rel}</ul>{card_cta(L[lang],"start")}</div>')
        ld=[{'@context':'https://schema.org','@type':'WebPage','name':t['h1'],'url':BASE+path,'description':t['desc'],'inLanguage':lang,'publisher':org(),
             'mainEntity':{'@type':'WebApplication','name':'Money Trackrr','url':BASE+'/','applicationCategory':'FinanceApplication','operatingSystem':'Any (web browser)','isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'PLN'}}},
            {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in t['faq']]}]
        write(path,shell(lang,f'{t["title"]} | Money Trackrr',t['desc'],path,alt,h,ld,BASE+f'/img/t_start_{lang}.jpg',tab=''))
    return PL,EN
