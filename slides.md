---
theme: none
title: 'AI la birou · Ghid practic'
titleTemplate: '%s'
favicon: favicon.svg
info: 'Reguli și sfaturi pentru folosirea asistenților AI în sectorul public din Republica Moldova.'
layout: cover
kicker: Ghid practic · CRAP
footer: Echipa CRAP · 2026
transition: fade
colorSchema: light
fonts:
  provider: none
---

# Inteligența artificială la birou

Reguli și sfaturi pentru angajații din sectorul public.

<!--
Bună ziua. În următoarea jumătate de oră vorbim despre asistenții AI de tip chat: ChatGPT, Claude și celelalte.

Nu e o prelegere tehnică. Nu aveți nevoie să știți cum sunt construite. Vreau să plecați cu trei lucruri: ce date nu introduceți niciodată, cum cereți ca să primiți un răspuns util și ce verificați înainte să semnați.
-->

---
kicker: Pe scurt
---

# Ce învățăm astăzi

<div class="grid grid-cols-3 gap-4">

<FeatureCard icon="i-lucide-cpu" title="Cum funcționează">
Doar cât îți trebuie ca să înțelegi regulile.
</FeatureCard>

<FeatureCard icon="i-lucide-shield-check" title="Ce date poți folosi">
Ce nu introduci niciodată și ce setări verifici.
</FeatureCard>

<FeatureCard icon="i-lucide-message-square-text" title="Cum lucrezi și ceri">
Obiceiuri și o rețetă pentru cereri clare.
</FeatureCard>

<FeatureCard icon="i-lucide-sliders-horizontal" title="Personalizare">
Asistentul învață cum lucrezi tu.
</FeatureCard>

<FeatureCard icon="i-lucide-folder-open" title="Proiecte">
Un spațiu de lucru pentru sarcinile care se repetă.
</FeatureCard>

<FeatureCard icon="i-lucide-briefcase" title="Cazuri reale">
Sarcini de birou, făcute corect cu AI.
</FeatureCard>

</div>

<!--
Acesta e traseul. Începem cu foarte puțină teorie, doar cât să înțelegem de ce există regulile.

Apoi trecem la date, care e partea cea mai importantă. Urmează cum lucrăm și cum cerem, cum îl personalizăm și cum folosim proiectele. La final vedem câteva sarcini reale, de la cap la coadă.

Verificarea nu are capitol separat. O facem de fiecare dată când apare, acolo unde are sens.
-->

---
layout: statement
kicker: Regula de bază
---

# AI-ul scrie ciorna. Tu semnezi.

Orice text produs cu AI devine documentul tău în clipa în care îl trimiți sau îl semnezi.

<!--
Dacă rețineți o singură frază din toată prelegerea, să fie aceasta.

Asistentul vă poate scrie prima variantă a unui răspuns, a unui rezumat, a unei scrisori. Dar în momentul în care o trimiteți, nu mai e textul lui. E al vostru și al instituției.

De aici vin toate celelalte reguli: ce îi dăm, cum îi cerem și ce verificăm.
-->

---
layout: section
number: '01'
---

# Cum funcționează, pe scurt

Doar cât îți trebuie ca să înțelegi regulile.

<!--
Primul capitol e scurt. Două idei, atât.
-->

---
kicker: Cum funcționează
---

# Nu caută. Completează.

<div class="grid grid-cols-5 gap-8 items-center">

<div class="col-span-3">

<Autocomplete :steps="[
  { text: 'Petițiile se examinează potrivit', chips: ['Legii', 'Codului', 'prevederilor'], pick: 0 },
  { text: 'Petițiile se examinează potrivit Legii', chips: ['nr.', 'cu', 'privind'], pick: 0 },
  { text: 'Petițiile se examinează potrivit Legii nr.', chips: ['190/1994', '116/2018', '544/2001'], pick: 0 },
]" />

</div>

<div class="col-span-2 lead">

Ca tastatura telefonului: propune cuvântul care **urmează de obicei**.

Legea nr. 190/1994 a fost citată ani la rând. Sună corect. E **abrogată** din 2019.

</div>

</div>

<!--
Cum funcționează un asistent AI? Gândiți-vă la tastatura telefonului. Când scrieți un mesaj, vă propune trei cuvinte deasupra tastelor: pe cele care urmează de obicei după ce ați scris.

Asistentul face același lucru, doar că a citit o cantitate enormă de text. Nu caută răspunsul într-o bază de date. Scrie, cuvânt cu cuvânt, ce urmează cel mai des.

Exemplul de aici e real. Ani de zile, petițiile din Moldova s-au examinat potrivit Legii nr. 190 din 1994. E în mii de documente, deci e continuarea cea mai probabilă. Numai că legea a fost abrogată în 2019, odată cu intrarea în vigoare a Codului administrativ.

Asta e ideea de reținut: asistentul alege ce sună firesc, nu ce e adevărat. De cele mai multe ori cele două coincid. Când nu coincid, răspunsul sună la fel de sigur.
-->

---
layout: split
kicker: Cum funcționează
ratio: 2/5
---

# Dă-i documentul, nu te baza pe memoria lui

::left::

**Din memorie**, poate inventa sau poate folosi o formă veche a legii.

**Cu documentul atașat**, răspunsul se sprijină pe text și îl poți verifica.

<Callout type="tip" class="mt-5">
Cere-i să răspundă doar din documentul primit și să indice articolul.
</Callout>

::right::

<ChatWindow>
<ChatMsg from="you">

<span class="i-lucide-paperclip" /> *Codul administrativ, extras.pdf*

Care este termenul de răspuns la o petiție? Răspunde doar din textul atașat.

</ChatMsg>
<ChatMsg from="ai">

Potrivit art. 60 din textul atașat, termenul general este de **30 de zile**. Poate fi prelungit cu cel mult 15 zile, cu informarea scrisă a petiționarului.

</ChatMsg>
</ChatWindow>

<!--
A doua idee: asistentul are două surse. Memoria lui, adică ce a citit cândva, și ce îi dați voi în conversație.

Din memorie, riscul e cel de pe slide-ul anterior: o lege veche sau un articol inventat. Când îi atașați documentul și îi cereți să răspundă doar din el, răspunsul se sprijină pe text. Și, foarte important, îl puteți verifica: deschideți documentul și căutați articolul 60.

Obiceiul de luat de aici: pentru orice întrebare despre o lege sau o procedură, dați-i textul. Nu îl întrebați din memorie.
-->

---
kicker: Cum funcționează
---

# Ce poți să-i dai

<div class="grid grid-cols-3 gap-4">

<FeatureCard icon="i-lucide-type" title="Text">
Lipit direct în chat. Cel mai sigur rezultat.
</FeatureCard>

<FeatureCard icon="i-lucide-file-text" title="Documente">
Word, PDF, PowerPoint.
</FeatureCard>

<FeatureCard icon="i-lucide-table" title="Tabele">
Excel sau CSV, pe care le poate analiza.
</FeatureCard>

<FeatureCard icon="i-lucide-image" title="Imagini">
Poze, scanări, capturi de ecran.
</FeatureCard>

<FeatureCard icon="i-lucide-mic" title="Voce">
Vorbești în loc să scrii.
</FeatureCard>

<FeatureCard icon="i-lucide-globe" title="Pagini web">
Un link sau o căutare pe internet.
</FeatureCard>

</div>

<Callout type="warn" class="mt-5">
Pentru tot ce încarci se aplică aceleași reguli de date.
</Callout>

<!--
Ce îi puteți da asistentului, concret?

Text, lipit direct în conversație. Este forma cu care lucrează cel mai bine.

Documente: Word, PDF, prezentări. Le atașați cu agrafa de lângă câmpul de scris.

Tabele Excel sau CSV: le poate citi și analiza, de exemplu să grupeze sau să numere. Cifrele le verificați totuși voi, vom vedea de ce.

Imagini: o poză, o scanare, o captură de ecran. Le poate citi, dar mai puțin sigur decât textul.

Vocea: în ambele aplicații puteți vorbi în loc să scrieți, util pe telefon.

Și paginile web: îi dați un link sau îi cereți să caute pe internet.

Un singur avertisment, valabil pentru toate: ce încărcați pleacă la fel ca un text scris. Regulile de date din capitolul trei se aplică și pozelor, și fișierelor.
-->

---
kicker: Cum funcționează
---

# Ce instrument alegi

<div class="grid grid-cols-2 gap-5">

<FeatureCard icon="i-lucide-message-circle" title="ChatGPT">
Cel mai larg set de funcții: căutare pe internet, imagini, voce, analiză de tabele, proiecte.
</FeatureCard>

<FeatureCard icon="i-lucide-message-circle" title="Claude">
Orientat pe texte și documente: proiecte, fișiere Word și Excel create direct în chat.
</FeatureCard>

</div>

<p class="muted mt-5">Gemini și Copilot funcționează asemănător. Regulile din prelegere sunt aceleași pentru toate.</p>

<!--
Ce instrument folosiți? Pentru munca de zi cu zi, oricare dintre primele două. Ambele au variantă gratuită, ambele au proiecte, ambele citesc documente.

ChatGPT are cele mai multe funcții la un loc: caută pe internet, generează imagini, are mod vocal, analizează tabele.

Claude e construit mai mult în jurul lucrului cu texte și documente. Poate crea direct un fișier Word sau Excel pe care îl descărcați.

Gemini, de la Google, și Copilot, de la Microsoft, funcționează asemănător. Dacă vă e mai comod unul dintre ele, regulile din prelegere sunt aceleași.
-->

---
layout: section
number: '02'
---

# Ce nu poate face

Limitele pe care trebuie să le ai mereu în minte.

<!--
Al doilea capitol: limitele. Nu ca să vă sperii, ci ca să știți unde să fiți atenți.
-->

---
layout: split
kicker: Ce nu poate face
ratio: 2/5
---

# Sună sigur chiar când greșește

::left::

Când nu știe, asistentul **nu se oprește**. Completează cu ceva plauzibil: un articol, o cifră, o sursă.

<Callout type="warn" title="În realitate" class="mt-5">
Termenul e în art. 60 și este de 30 de zile. Art. 148 nu are legătură.
</Callout>

<p class="muted text-base mt-4">Orice articol sau sursă: o deschizi înainte s-o folosești.</p>

::right::

<ChatWindow>
<ChatMsg from="you">

Ce articol din Codul administrativ stabilește termenul de răspuns la petiții?

</ChatMsg>
<ChatMsg from="ai">

Termenul este stabilit de <span class="flag">art. 148 alin. (3)</span> din Codul administrativ, care prevede un termen de <span class="flag">15 zile lucrătoare</span>.

</ChatMsg>
</ChatWindow>

<!--
Iată cum arată o greșeală. Întrebarea e corectă, răspunsul e clar, formulat ca într-un act oficial. Și e greșit de două ori: articolul nu e cel bun, iar termenul nu e 15 zile lucrătoare, ci 30 de zile.

Observați că nimic din răspuns nu vă avertizează. Nu scrie "nu sunt sigur". Tonul e exact la fel ca atunci când are dreptate.

De aceea regula e simplă: orice articol de lege, orice cifră, orice sursă citată o deschideți și o găsiți voi, înainte s-o folosiți. Dacă nu o găsiți, o scoateți.
-->

---
layout: split
kicker: Ce nu poate face
ratio: 1/2
---

# Nu lăsa un sistem să decidă despre oameni

::left::

<Steps vertical :items="[
  { title: 'Un algoritm al fiscului olandez', text: 'Căuta fraude la alocațiile pentru îngrijirea copiilor.' },
  { title: 'Dubla cetățenie, factor de risc', text: 'Naționalitatea a devenit motiv de suspiciune.' },
  { title: 'Zeci de mii de familii', text: 'Etichetate greșit și obligate să returneze banii.' },
]" />

::right::

<Callout type="rule" title="Regula">
Deciziile despre drepturile unei persoane le ia un om. AI-ul poate pregăti, nu poate hotărî.
</Callout>

<p class="muted mt-4">Autoritatea fiscală a fost sancționată pentru prelucrare ilegală și discriminatorie a datelor.</p>

<!--
Al doilea tip de greșeală e mai grav, pentru că se repetă la mii de oameni deodată.

În Țările de Jos, autoritatea fiscală a folosit un sistem automat ca să depisteze fraudele la alocațiile pentru îngrijirea copiilor. Sistemul a tratat dubla cetățenie drept factor de risc. Zeci de mii de familii au fost etichetate drept fraudatoare și obligate să restituie ajutoarele, adesea pentru greșeli mici sau inexistente. Autoritatea a fost amendată, iar scandalul a dus în 2021 la demisia guvernului.

Nu era un chat ca cele de azi, dar lecția e aceeași: un sistem nu poate garanta că e imparțial. Orice decizie despre o persoană, o cerere aprobată sau respinsă, o evaluare, o sancțiune, o ia un om care a verificat.
-->

---
layout: split
kicker: Ce nu poate face
ratio: 3/5
---

# Îți dă dreptate prea ușor

::left::

<WhyHow stacked>
<template #why>

Tinde să confirme ce crezi deja. Un raport poate "dovedi" o decizie luată, fără să-i arate punctele slabe.

</template>
<template #how>

Cere-i explicit contrariul: "Ce ar putea fi greșit aici? Cine ar fi dezavantajat?"

</template>
</WhyHow>

::right::

<ChatWindow>
<ChatMsg from="you">

Iată planul nostru. Acum fă-te că ești cel mai sever critic al lui: ce ar putea ieși prost?

</ChatMsg>
</ChatWindow>

<!--
O limită mai puțin cunoscută: asistenții tind să vă dea dreptate. Dacă întrebați "e bun planul meu?", de cele mai multe ori o să vă spună că da, cu câteva sugestii politicoase.

Asta e periculos când pregătiți o decizie. Primiți un text care o confirmă, fără riscurile ei.

Soluția e să cereți explicit opusul. "Joacă rolul unui critic." "Cine ar fi dezavantajat?" "Care sunt trei argumente împotrivă?" Răspunsul devine mult mai util.
-->

---
layout: section
number: '03'
---

# Reguli pentru date

Cel mai important capitol al prelegerii.

<!--
Acum, capitolul cel mai important. Dacă greșim aici, greșeala nu mai poate fi reparată, pentru că textul a plecat deja din instituție.
-->

---
layout: statement
kicker: Testul simplu
---

# Întreabă-te: aș putea publica textul ăsta mâine?

Dacă răspunsul este nu, textul nu intră într-un instrument AI public.

<!--
Un test pe care îl puteți face în două secunde, înainte de orice lipire în chat.

Dacă textul ar putea apărea mâine pe site-ul instituției fără probleme, îl puteți folosi. Dacă nu, nu îl introduceți într-un instrument public.

De ce? Pentru că un text lipit într-un chat pleacă pe serverele unei firme private, de obicei din afara țării. Nu mai controlați ce se întâmplă cu el.
-->

---
kicker: Reguli pentru date
---

# Nu introduce niciodată

<div class="grid grid-cols-5 gap-3">

<FeatureCard stacked icon="i-lucide-id-card" title="Date personale">
Nume, IDNP, adrese, sănătate.
</FeatureCard>

<FeatureCard stacked icon="i-lucide-file-lock" title="Documente confidențiale">
Dosare, note interne nepublicate.
</FeatureCard>

<FeatureCard stacked icon="i-lucide-gavel" title="Achiziții în curs">
Oferte, evaluări.
</FeatureCard>

<FeatureCard stacked icon="i-lucide-lock" title="Secret de stat">
Orice informație clasificată.
</FeatureCard>

<FeatureCard stacked icon="i-lucide-key-round" title="Parole">
Și alte date de acces.
</FeatureCard>

</div>

<Callout type="tip" title="Documentele generale sunt în regulă" class="mt-6">
Legi, ghiduri publicate, modele de documente fără date personale.
</Callout>

<!--
Cinci categorii care nu intră niciodată într-un chat public.

Datele personale: nume, IDNP, adrese, orice informație despre sănătate. Documentele cu conținut confidențial: dosare, note interne care nu au fost publicate. Achizițiile în curs. Orice informație secretă. Și parolele sau alte date de acces.

Dar atenție la cealaltă parte, la fel de importantă: nu toate documentele sunt interzise. O lege, un ghid metodologic publicat, un model de cerere fără date personale, toate se pot folosi liniștit. Regula e despre conținut, nu despre faptul că e un document.

Și dacă nu sunteți siguri într-un caz anume, tratați textul ca fiind confidențial.
-->

---
kicker: Reguli pentru date
---

# Anonimizează pe bune, nu doar numele

<div class="grid grid-cols-2 gap-6">

<Verdict type="bad" label="Doar fără nume">

Un elev din <span class="flag">clasa a VI-a B</span> a <span class="flag">Gimnaziului nr. 2</span> din [orașul] este agresat de doi colegi. <span class="flag">Mama lui predă în aceeași școală.</span>

<p class="muted text-base mt-3">Clasa, școala și mama îl arată pe copil.</p>

</Verdict>

<Verdict type="good" label="Anonimizat">

<span class="placeholder">[Elevul]</span>, 12 ani, este agresat verbal de doi colegi de trei săptămâni. Ce pași recomanzi pentru diriginte și pentru discuția cu părinții?

<p class="muted text-base mt-3">Rămâne doar ce trebuie pentru sfat.</p>

</Verdict>

</div>

<!--
Anonimizarea înseamnă mai mult decât să scoateți numele.

În stânga nu apare niciun nume. Dar clasa, școala și faptul că mama predă acolo sunt suficiente ca oricine din oraș să știe despre ce copil e vorba. Și e un copil într-o situație de bullying, deci o informație foarte sensibilă.

În dreapta păstrăm doar ce îi trebuie asistentului ca să dea un sfat bun: vârsta, tipul de agresiune, de cât timp durează. Sfatul primit va fi la fel de util.

Regula: întrebați-vă dacă cineva care cunoaște comunitatea ar putea recunoaște persoana. Dacă da, mai scoateți detalii.
-->

---
kicker: Reguli pentru date
---

# Verifică azi două setări

| Instrument | Oprește antrenarea pe conversații | Chat fără istoric |
|---|---|---|
| **ChatGPT** | Settings › Data controls › *Improve the model for everyone* | Temporary chat |
| **Claude** | Settings › Privacy › *Model Improvement* | Incognito |
| **Gemini** | Dezactivează *History* | Temporary chat |
| **Copilot** | Profile › Privacy › *Training on conversation activity* | — |


<!--
Două setări pe care merită să le verificați chiar azi, după prelegere.

Prima: antrenarea. Implicit, mai multe instrumente pot folosi conversațiile voastre ca să-și îmbunătățească modelele. Puteți opri asta din setări; pe slide aveți calea pentru fiecare.

A doua: chatul fără istoric. Se numește Temporary chat sau Incognito. Conversația nu se salvează în istoric și nu intră în memorie. E bun pentru o întrebare rapidă.

Atenție: nici una dintre aceste setări nu face ca datele interzise să devină permise. Ele reduc riscul, nu îl elimină.

Denumirile din meniuri se schimbă des; dacă nu le găsiți exact așa, căutați în setări secțiunea de confidențialitate sau Data controls.
-->

---
layout: section
number: '04'
---

# Reguli de lucru

Obiceiuri mici care schimbă calitatea răspunsurilor.

<!--
Capitolul patru: câteva obiceiuri de lucru. Fiecare vine cu motivul și cu ce faceți concret.
-->

---
layout: split
kicker: Reguli de lucru
ratio: 3/5
---

# O conversație, o sarcină

::left::

<WhyHow stacked>
<template #why>

Cu cât conversația e mai lungă, cu atât răspunsurile devin mai slabe. Ce era la mijloc se pierde.

</template>
<template #how>

Sarcină nouă, conversație nouă. Dacă una s-a lungit, cere-i un rezumat și continuă într-o conversație nouă.

</template>
</WhyHow>

::right::

<LongChat />

<!--
Primul obicei: o conversație pentru o sarcină.

Asistentul "ține minte" ce e în conversația curentă, dar nu egal. Reține bine începutul și finalul. Ce e la mijloc se estompează. Cu cât conversația e mai lungă, cu atât mai multe lucruri se pierd, iar răspunsurile devin mai vagi sau încep să se contrazică.

Deci: sarcină nouă, conversație nouă. Iar dacă ați lucrat mult într-una și simțiți că răspunsurile se strică, cereți-i un rezumat al deciziilor de până acum și lipiți-l într-o conversație nouă.
-->

---
kicker: Reguli de lucru
---

# Textul merge cel mai bine. Imaginile, mai greu.

<WhyHow>
<template #why>

Scanările, pozele, graficele și tabelele complicate sunt citite mai prost decât textul. Textul mic sau strâmb poate fi citit greșit.

</template>
<template #how>

Dă-i textul ca text: Word sau PDF cu text, nu scanat. Dacă îi dai o imagine, verifică fiecare cifră pe care a citit-o.

</template>
</WhyHow>

<!--
Al doilea obicei. Asistenții sunt construiți în primul rând pentru text. Pot citi și imagini, dar mai prost.

O scanare strâmbă, un tabel fotografiat cu telefonul, un grafic: acolo apar cele mai multe greșeli de citire. O cifră citită greșit dintr-un tabel scanat arată exact ca una corectă.

Deci, când puteți, dați-i textul ca text: documentul Word original sau un PDF din care se poate copia textul. Iar dacă trebuie neapărat să-i dați o imagine, verificați fiecare cifră pe care a extras-o.
-->

---
kicker: Reguli de lucru
---

# Documentele lungi: spune-i unde să se uite

<WhyHow>
<template #why>

Într-un document lung, ce e la mijloc se pierde mai ușor decât începutul și finalul.

</template>
<template #how>

- Indică secțiunea sau capitolul.
- Cere pe bucăți, nu tot odată.
- Cere pagina pentru fiecare afirmație.

</template>
</WhyHow>

<!--
Același fenomen ca la conversațiile lungi apare și la documentele lungi. Într-un raport de o sută de pagini, capitolele din mijloc sunt cele mai expuse.

Trei lucruri ajută. Spuneți-i exact unde să caute: "capitolul 3", "anexa 2". Lucrați pe bucăți: întâi primul capitol, apoi al doilea. Și cereți-i pagina pentru fiecare afirmație, ca să puteți verifica repede.

Ultimul punct e și verificarea voastră: deschideți două-trei pagini indicate și vedeți dacă scrie acolo ce zice el.
-->

---
kicker: Reguli de lucru
---

# Cifrele le calculezi tu

<WhyHow>
<template #why>

Nu calculează ca un calculator. Scrie cifra care pare probabilă, așa că un total sau un procent poate ieși greșit.

</template>
<template #how>

Cere-i formula și rulează-o în Excel. Caută fiecare cifră din text în sursă înainte s-o folosești.

</template>
</WhyHow>

<!--
Vă amintiți tastatura telefonului? La cifre, asta e o problemă. Asistentul nu adună, ci scrie numărul care pare potrivit. Un total, un procent, o medie pot ieși greșite, chiar dacă arată plauzibil.

Unele instrumente rulează efectiv calcule, dar nu vă puteți baza pe asta fără să verificați.

Ce faceți: cereți-i formula și o rulați voi în Excel. Iar orice cifră care ajunge într-un document, o căutați în sursa originală.
-->

---
kicker: Reguli de lucru
---

# Nu știe ce s-a schimbat recent

<WhyHow>
<template #why>

A învățat din texte până la o anumită dată. Legile se modifică după aceea, iar el nu află.

</template>
<template #how>

Ia textul în vigoare de pe **legis.md** și dă-i-l tu. Dacă folosește căutarea pe internet, deschide fiecare sursă.

</template>
</WhyHow>

<!--
Ultimul obicei din capitol. Fiecare asistent a învățat din texte până la o anumită dată. Tot ce s-a schimbat după, nu știe. Iar legislația se schimbă des.

Sursa sigură pentru legislația Republicii Moldova este legis.md, cu forma în vigoare. Luați textul de acolo și dați-i-l în conversație.

Unele instrumente caută și pe internet. E util, dar deschideți fiecare link: uneori sursa nu spune ce afirmă asistentul, alteori e un site din altă țară.
-->

---
layout: split
kicker: Reguli de lucru
ratio: 3/5
---

# Textele publice le scrii tu. AI-ul le corectează.

::left::

<WhyHow stacked>
<template #why>

Furnizorii încep să marcheze textele generate, iar oamenii recunosc tot mai ușor stilul lor. Un text oficial care sună generat scade încrederea.

</template>
<template #how>

Comunicatele și textele publice le scrii tu. AI-ul corectează: punctuație, diacritice, greșeli de tipar.

</template>
</WhyHow>

::right::

<ChatWindow>
<ChatMsg from="you">

Corectează doar punctuația, diacriticele și greșelile de tipar. Nu schimba formulările. La final, listează ce ai modificat.

</ChatMsg>
</ChatWindow>

<!--
O regulă despre textele care ies în public: comunicate, anunțuri pe site, scrisori către cetățeni.

Furnizorii de AI lucrează la metode de a marca textele generate. Google, de exemplu, folosește un marcaj invizibil numit SynthID în textele produse de Gemini, iar legislația europeană cere tot mai mult ca furnizorii să marcheze conținutul generat. În plus, oamenii au învățat să recunoască stilul tipic al unui text scris de AI.

Un text oficial care sună a generat automat scade încrederea în instituție, chiar dacă e corect.

De aceea, pentru textele publice: le scrieți voi, iar AI-ul vă ajută la tehnoredactare. Punctuație, diacritice, greșeli de tipar, o frază prea lungă. Observați cererea din dreapta: "nu schimba formulările" și "listează ce ai modificat". Așa textul rămâne al vostru, iar voi vedeți exact ce s-a schimbat.
-->

---
layout: section
number: '05'
---

# Cum ceri

O cerere clară primește un răspuns util.

<!--
Capitolul cinci: cum formulăm cererile.
-->

---
kicker: Cum ceri
---

# Pune-ți trei întrebări înainte de orice sarcină

<div class="max-w-3xl">

<Steps vertical :items="[
  { title: 'Am voie să introduc aceste informații?' },
  { title: 'Voi verifica rezultatul?' },
  { title: 'Îmi asum rezultatul?' },
]" />

</div>

<p class="lead mt-6">Dacă răspunzi "da" la toate trei, poți folosi AI-ul.</p>

<!--
Înainte de a scrie cererea, trei întrebări.

Am voie să introduc aceste informații? Asta e capitolul despre date.

Voi verifica rezultatul? Dacă nu aveți timp sau mijloace să verificați, nu folosiți AI-ul pentru sarcina asta.

Îmi asum rezultatul? Pentru că, așa cum am spus la început, voi semnați.

Trei de da înseamnă că puteți merge mai departe.
-->

---
kicker: Cum ceri · CO-STAR
---

# CO-STAR: șase lucruri de spus în cerere

<div class="grid grid-cols-3 gap-4">

<FeatureCard icon="i-lucide-map-pin" title="C · Context">
Cine ești, ce s-a întâmplat.
</FeatureCard>

<FeatureCard icon="i-lucide-target" title="O · Obiectiv">
Ce trebuie să rezulte.
</FeatureCard>

<FeatureCard icon="i-lucide-pen-line" title="S · Stil">
Administrativ, simplu, tehnic.
</FeatureCard>

<FeatureCard icon="i-lucide-volume-2" title="T · Ton">
Neutru, formal, empatic.
</FeatureCard>

<FeatureCard icon="i-lucide-users" title="A · Audiență">
Cine va citi rezultatul.
</FeatureCard>

<FeatureCard icon="i-lucide-layout-list" title="R · Răspuns">
Formatul, lungimea, limitele.
</FeatureCard>

</div>

<!--
O rețetă care ajută la orice cerere: CO-STAR. Fiecare literă e un lucru pe care asistentul nu îl poate ghici singur.

C, contextul: cine sunteți și ce s-a întâmplat. O, obiectivul: ce trebuie să iasă, o scrisoare, un rezumat, un tabel.

S, stilul: administrativ, simplu sau tehnic. T, tonul: neutru, formal, empatic.

A, audiența: cine citește. Un text pentru conducere arată altfel decât unul pentru părinți.

Și R, răspunsul: formatul, lungimea și limitele, de exemplu "o pagină", "fără liste", "doar din documentul atașat".

Nu trebuie toate de fiecare dată. Dar cu cât lipsesc mai multe, cu atât asistentul completează mai mult de la el. Să vedem pe un exemplu.
-->

---
kicker: Cum ceri · CO-STAR
---

# Construiește cererea literă cu literă

<div class="grid grid-cols-5 gap-6 items-start">

<div class="col-span-2">

<Verdict type="bad" label="Începutul">

"Scrie ceva despre bullying pentru părinți."

<p class="muted text-base mt-3">Primești un text bun pentru oricine, deci pentru nimeni.</p>

</Verdict>

</div>

<div class="col-span-3 prompt-box">

<PromptPart v-click letter="C">Sunt psiholog și lucrez cu școlile din raion. La clasele a V-a s-au semnalat mai multe cazuri de bullying.</PromptPart>
<PromptPart v-click letter="O">Scrie o scrisoare pentru părinți: să recunoască semnele și să știe cui se adresează.</PromptPart>
<PromptPart v-click letter="S">Stil simplu, fără termeni de specialitate.</PromptPart>
<PromptPart v-click letter="T">Ton calm și empatic, fără să alarmeze.</PromptPart>
<PromptPart v-click letter="A">Cititorii: părinți ai copiilor de 10-11 ani.</PromptPart>
<PromptPart v-click letter="R">Cel mult o pagină: trei semne, trei pași, un contact [de completat].</PromptPart>

</div>

</div>

<style>
.prompt-box { background: var(--c-surface); border: 1px solid var(--c-rule); border-radius: var(--r-lg); box-shadow: var(--shadow); padding: 1rem 1.2rem; font-size: 1rem; display: flex; flex-direction: column; gap: 0.45rem; min-height: 18rem; }
</style>

<!--
Acum construim o cerere pas cu pas, literă cu literă, pe un exemplu din domeniul nostru.

Pornim de la cererea pe care o scrie aproape oricine: "Scrie ceva despre bullying pentru părinți". Răspunsul va fi un text general, care putea fi scris pentru orice țară și orice vârstă.

[click] C, contextul: cine sunteți și ce s-a întâmplat. Fără nume, fără școală concretă.

[click] O, obiectivul: ce trebuie să rezulte. O scrisoare cu un scop clar.

[click] S, stilul: simplu, fără jargon.

[click] T, tonul: calm, empatic, nu alarmist. Pentru un subiect sensibil contează enorm.

[click] A, audiența: cine citește. Părinți ai copiilor de zece, unsprezece ani.

[click] R, răspunsul: formatul și lungimea. O pagină, trei semne, trei pași. Contactul îl lăsăm de completat de noi, ca să nu inventeze unul.

Comparați cele două cereri. A doua v-a luat un minut în plus și vă scutește de trei runde de corecturi.
-->

---
layout: split
kicker: Cum ceri
ratio: 2/5
---

# Corectează în loc să o iei de la capăt

::left::

1. **Cere-i să rămână în sursă**, ca să nu completeze singur.
2. **Ajustează prin cereri scurte**: "mai scurt", "mai formal".
3. **Lasă-l să te întrebe** când sarcina e complicată.

::right::

<ChatWindow>
<ChatMsg from="you">

Înainte să scrii, pune-mi întrebările de care ai nevoie ca scrisoarea să fie potrivită.

</ChatMsg>
<ChatMsg from="ai">

1. Școala are deja un responsabil pentru cazurile de bullying? 2. Scrisoarea pleacă pe hârtie sau pe e-mail?

</ChatMsg>
<ChatMsg from="you">

Scurtează la jumătate și păstrează lista de pași.

</ChatMsg>
</ChatWindow>

<!--
Primul răspuns rar e cel final. Nu o luați de la capăt: corectați.

Trei tehnici. Cereți-i să rămână în sursă: "dacă informația nu e în document, scrie că nu rezultă". Ajustați prin cereri scurte: "mai scurt", "mai formal", "fără liste".

Și una subestimată: lăsați-l să vă întrebe. Când sarcina e complicată, scrieți "înainte să începi, pune-mi întrebările de care ai nevoie". Întrebările lui vă arată ce informații lipseau din cerere.
-->

---
layout: section
number: '06'
---

# Personalizează asistentul

Spune o dată ce ai repeta de fiecare dată.

<!--
Capitolul șase: personalizarea. Până acum am pus totul în cerere. Multe lucruri însă se repetă: cine sunteți, cum vreți să scrie, ce să evite. Le putem spune o singură dată.
-->

---
layout: split
kicker: Personalizare
ratio: 1/2
---

# Spune-i o dată cine ești și cum lucrezi

::left::

Instrucțiunile se aplică **fiecărei conversații** noi.

- **ChatGPT**: Settings › Personalization › *Custom instructions*
- **Claude**: Settings › *Your Claude* › Instructions

<Callout type="warn" class="mt-5">
Rolul da, datele personale nu. Fără nume, IDNP sau telefon.
</Callout>

::right::

<div class="instr-card">

<div class="label"><span class="i-lucide-scroll-text" /> Instrucțiuni</div>

Lucrez într-o instituție publică din Republica Moldova, în domeniul educației. Scrie în română, cu diacritice. Răspunsuri scurte, fără emoji. Nu inventa legi sau cifre: dacă îți lipsește o informație, întreabă-mă.

</div>

<style>
.instr-card { background: var(--c-surface); border: 1px solid var(--c-rule); border-radius: var(--r-lg); box-shadow: var(--shadow); padding: 1.1rem 1.3rem; font-size: 1rem; line-height: 1.5; }
.instr-card .label { display: flex; align-items: center; gap: 0.35rem; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--c-accent); margin-bottom: 0.5rem; }
</style>

<!--
Ambele instrumente au un câmp de instrucțiuni generale. Ce scrieți acolo se aplică automat fiecărei conversații noi.

În ChatGPT îl găsiți în Settings, Personalization, Custom instructions. În Claude, în Settings, Your Claude, Instructions.

Ce merită pus acolo: domeniul în care lucrați, limba, cu diacritice, lungimea răspunsurilor, ce să nu facă. Uitați-vă la exemplul din dreapta: patru fraze care schimbă fiecare răspuns de acum înainte. Ultima e cea mai valoroasă: "nu inventa, întreabă-mă".

Atenție: instrucțiunile sunt tot date trimise firmei. Puneți rolul, nu numele, IDNP-ul sau telefonul vostru.
-->

---
kicker: Personalizare
---

# Arată-i cum scrii, nu doar descrie

<div class="grid grid-cols-2 gap-6">

<Verdict type="bad" label="Doar descriere">

"Scrie în stilul instituției."

<p class="muted text-base mt-3">Nu știe care e stilul instituției.</p>

</Verdict>

<Verdict type="good" label="Cu exemple">

"Mai jos sunt două scrisori aprobate. Scrie noua scrisoare în același stil și cu aceeași structură."

<p class="muted text-base mt-3">Exemplele, fără date personale.</p>

</Verdict>

</div>

<!--
Un sfat simplu care face o diferență mare: nu descrieți stilul, arătați-l.

"Scrie formal" sau "scrie în stilul instituției" înseamnă foarte puțin pentru asistent. Două exemple de scrisori aprobate, lipite în conversație sau puse într-un proiect, îi arată exact formulele de adresare, lungimea frazelor, structura.

Condiția e cea de la capitolul despre date: exemplele trebuie să fie fără date personale. Scoateți numele și adresele înainte.
-->

---
kicker: Personalizare
---

# Alege tonul și formatul o singură dată

<div class="grid grid-cols-2 gap-5">

<FeatureCard icon="i-lucide-sliders-horizontal" title="ChatGPT">
Settings › Personalization › <em>Base style and tone</em>: Professional sau Efficient. La <em>Characteristics</em>, Emojis: Less.
</FeatureCard>

<FeatureCard icon="i-lucide-sliders-horizontal" title="Claude">
Scrie-le direct în instrucțiuni: "fără emoji", "fără titluri", "paragrafe scurte".
</FeatureCard>

</div>

<!--
Pe lângă instrucțiuni, ChatGPT are și câteva reglaje gata făcute. În Personalization găsiți Base style and tone, unde puteți alege un stil profesional sau eficient. La Characteristics puteți reduce emoji-urile, titlurile și listele.

În Claude, aceleași preferințe le scrieți pur și simplu în instrucțiuni.

Pentru un text oficial, setarea care ajută cel mai mult e mai puține emoji și mai puține liste. Restul îl ajustați din cerere.
-->

---
layout: split
kicker: Personalizare
ratio: 3/5
---

# Memoria: utilă, dar verific-o

::left::

<WhyHow stacked>
<template #why>

Asistentul poate reține lucruri din conversații și le folosește mai târziu, inclusiv ce nu trebuia reținut.

</template>
<template #how>

Deschide lista din setări, la *Memory*, și șterge ce nu e necesar. Pentru o întrebare izolată, folosește chatul fără istoric.

</template>
</WhyHow>

::right::

<div class="mem">
<div class="mem-row"><span class="i-lucide-brain" /> Lucrează în domeniul educației</div>
<div class="mem-row"><span class="i-lucide-brain" /> Preferă răspunsuri scurte</div>
<div class="mem-row bad"><span class="i-lucide-brain" /> <span class="flag">Cazul elevului din clasa a VI-a B</span></div>
</div>

<style>
.mem { display: flex; flex-direction: column; gap: 0.6rem; }
.mem-row { display: flex; align-items: center; gap: 0.6rem; background: var(--c-surface); border: 1px solid var(--c-rule); border-radius: var(--r-md); padding: 0.7rem 1rem; font-size: 1rem; }
.mem-row span:first-child { color: var(--c-accent); }
.mem-row.bad { border-color: var(--c-bad); background: var(--c-bad-soft); }
</style>

<!--
Memoria e personalizarea care se face singură. Asistentul reține lucruri din conversații: unde lucrați, ce preferați. Data viitoare le folosește fără să i le mai spuneți. E comod.

Problema: poate reține și ce nu trebuia. Dacă într-o zi ați scăpat un detaliu despre un caz concret, s-ar putea să-l regăsiți în memorie.

Ce faceți: deschideți din când în când lista. În ChatGPT: Settings, Personalization, Memory, Manage. În Claude: Settings, Your Claude, butonul Manage de lângă memorie. Ștergeți ce nu e necesar. Iar pentru o întrebare izolată folosiți Temporary chat sau Incognito, care nu ajung în memorie.
-->

---
kicker: Personalizare
---

# Ce pui unde

<div class="grid grid-cols-3 gap-4">

<FeatureCard icon="i-lucide-user-round-cog" title="Instrucțiuni">
Ce e valabil mereu: domeniul, limba, formatul.
</FeatureCard>

<FeatureCard icon="i-lucide-folder-open" title="Proiect">
O sarcină care se repetă, cu documentele ei.
</FeatureCard>

<FeatureCard icon="i-lucide-message-square-text" title="Cererea">
Ce vrei acum, cu CO-STAR.
</FeatureCard>

</div>

<!--
Ca să nu vă încurcați, trei niveluri.

Instrucțiunile generale: ce e valabil pentru orice conversație. Domeniul, limba, formatul.

Proiectul: o sarcină anume care se repetă, de exemplu răspunsurile la petiții, cu documentele ei. Despre asta vorbim în capitolul următor.

Și cererea: ce vreți acum, construită cu CO-STAR. Cu cât sunt mai bine puse primele două niveluri, cu atât cererea devine mai scurtă.
-->

---
layout: section
number: '07'
---

# Proiecte: spațiul tău de lucru

Pentru sarcinile pe care le faci des.

<!--
Capitolul șapte: proiectele. Pentru sarcinile pe care le faceți săptămânal, e probabil funcția cea mai utilă.
-->

---
layout: split
kicker: Proiecte
---

# Folosește un proiect pentru sarcinile care se repetă

::left::

Un proiect este un dosar cu trei lucruri:

1. **Instrucțiuni** care se aplică fiecărei conversații
2. **Fișiere** de referință
3. **Conversațiile** despre aceeași temă

<p class="lead mt-4">Nu mai repeți contextul de fiecare dată, iar răspunsurile sunt mai constante.</p>

::right::

<ProjectWindow name="Comunicate de presă" :files="['Ghid de stil.docx', 'Comunicat-model.docx']" :chats="['Comunicat: program de vară', 'Comunicat: seminar pentru diriginți']">

Scrii comunicate de presă pentru instituție. Ton neutru, fraze scurte, cel mult 250 de cuvinte.

</ProjectWindow>

<!--
Un proiect e ca un dosar în care asistentul lucrează. Are trei părți.

Instrucțiuni proprii, care se aplică doar conversațiilor din proiect. Fișiere de referință: un ghid de stil, un model aprobat, legea aplicabilă. Și conversațiile, toate pe aceeași temă, la un loc.

Avantajul: nu mai lipiți de fiecare dată același context. Iar pentru că pornește mereu de la aceleași instrucțiuni și aceleași modele, răspunsurile sunt mai constante de la o zi la alta.
-->

---
kicker: Proiecte
---

# Unde găsești proiectele

<div class="grid grid-cols-2 gap-4">

<FeatureCard icon="i-lucide-folder" title="ChatGPT: Projects">
În bara din stânga, pe toate planurile, inclusiv gratuit.
</FeatureCard>

<FeatureCard icon="i-lucide-folder" title="Claude: Projects">
În bara din stânga, pe toate planurile. Cel mult 5 proiecte gratuit.
</FeatureCard>

</div>

<p class="muted mt-5">Gemini și Copilot au o funcție asemănătoare, numită <strong>Notebooks</strong>.</p>

<!--
Unde le găsiți. În ChatGPT și în Claude, proiectele sunt în bara din stânga, chiar și în varianta gratuită. Varianta gratuită are limite, de exemplu Claude permite cel mult cinci proiecte, dar pentru început e suficient.

Gemini și Copilot au o funcție asemănătoare, numită Notebooks.
-->

---
kicker: Proiecte
---

# Creează un proiect în patru pași

<Steps :items="[
  { title: 'Proiect nou', text: 'Projects, în bara din stânga. Dă-i un nume clar.' },
  { title: 'Instrucțiuni', text: 'Rolul, tonul, structura și limitele.' },
  { title: 'Fișiere', text: 'Doar documente pe care ai voie să le folosești.' },
  { title: 'Lucrezi în el', text: 'Fiecare sarcină nouă, o conversație nouă în proiect.' },
]" />

<Callout type="tip" class="mt-6">
În ChatGPT, instrucțiunile se scriu din meniul ••• › Project settings. În Claude, din Set project instructions.
</Callout>

<!--
Crearea durează cinci minute.

Unu: un proiect nou, cu un nume clar, de exemplu "Răspunsuri la petiții".

Doi: instrucțiunile. Aici scrieți rolul, tonul, structura răspunsului și limitele, adică ce nu are voie să facă.

Trei: fișierele. Doar documente pe care ai voie să le folosești, conform regulilor de date.

Patru: lucrați în el. Și aici se aplică regula de mai devreme: fiecare sarcină nouă, o conversație nouă, dar în interiorul proiectului.
-->

---
layout: split
kicker: Proiecte · Exemplu
ratio: 2/5
---

# Exemplu: proiectul "Răspunsuri la petiții"

::left::

**În instrucțiuni** scrii o singură dată rolul, tonul, structura și limitele.

**În fișiere** pui legea și scrisorile-model aprobate. Asistentul le copiază formatul.

<Callout type="tip" class="mt-5">
Ce nu e în fișiere marchează [DE COMPLETAT], nu inventează.
</Callout>

::right::

<ProjectWindow name="Răspunsuri la petiții" :files="['Codul administrativ, art. 60, 72-78', 'Modele de răspuns']">

Ești consilier în [compartiment] și redactezi proiecte de răspuns la petiții.

- Redactează EXACT după "Modele de răspuns": antet, număr, destinatar, semnătură.
- Folosește doar fișierele din proiect. Ce lipsește, marchezi [DE COMPLETAT].
- La final: secțiunea "De verificat de redactor".

</ProjectWindow>

<!--
Iată un proiect complet, pe care îl folosim și în demonstrație.

În instrucțiuni: rolul, formatul și două limite importante. Formatul e cel mai vizibil câștig: îi cerem să redacteze exact după scrisorile-model aprobate, cu antet, număr, destinatar, semnătură și executor. Limitele: folosește doar fișierele din proiect, iar ce nu găsește marchează "de completat" în loc să inventeze. Și îi mai cerem ceva util: la final, o listă cu ce trebuie să verificăm noi.

În fișiere sunt doar două documente: extrasul din Codul administrativ, de pe legis.md, și trei scrisori-model complete, pentru răspuns pe fond, readresare și prelungirea termenului. Niciunul nu conține date personale.

Toate aceste materiale sunt în kitul de demonstrație, gata de încărcat.
-->

---
layout: split
kicker: Proiecte · Exemplu
ratio: 2/5
---

# Cererea devine scurtă

::left::

Regulile, legea și modelul sunt deja în proiect. Lipești petiția, **anonimizată**, și atât.

<Callout type="warn" class="mt-5">
Răspunsul pare gata de trimis. Nu este încă.
</Callout>

::right::

<ChatWindow title="Răspunsuri la petiții">
<ChatMsg from="you">

[Petiționarul] semnalează că iluminatul stradal de pe [strada] nu funcționează de trei luni.

</ChatMsg>
<ChatMsg from="ai">

Model folosit: 2. **Cu privire la:** readresarea petiției... În conformitate cu art. 74 din Codul administrativ, originalul petiției a fost expediat [DE COMPLETAT: autoritatea competentă] în 5 zile lucrătoare...

</ChatMsg>
</ChatWindow>

<!--
Acum folosim proiectul. Deschidem o conversație nouă în el și lipim petiția, deja anonimizată. Nu mai scriem nimic altceva: rolul, tonul, legea și structura sunt deja acolo.

Petiția e despre iluminatul stradal, care nu ține de competența noastră. Asistentul a recunoscut asta, a ales modelul de readresare și a citat articolul 74: cinci zile lucrătoare. Scrisoarea arată ca una de-a noastră: antet, număr, "cu privire la", semnătură. Iar autoritatea competentă, care nu era în fișiere, a marcat-o "de completat" în loc s-o ghicească.

Pare gata de trimis. Nu este încă. Urmează verificarea.

[Demonstrație live: kitul "raspunsuri-la-petitii", petiția B.]
-->

---
kicker: Proiecte · Exemplu
---

# Înainte să semnezi, verifici patru lucruri

<Steps :cols="2" :items="[
  { title: 'Articolele', text: 'Le găsești în fișierul cu legea. Art. 74 spune exact asta?' },
  { title: 'Termenele', text: '5 zile lucrătoare, 30 de zile: le compari cu textul.' },
  { title: 'Ce a marcat [DE COMPLETAT]', text: 'Autoritatea competentă, numerele: le completezi tu.' },
  { title: 'Tonul și promisiunile', text: 'Nu promite ce instituția nu poate face.' },
]" />

<!--
Patru verificări, care durează două minute.

Articolele: deschideți fișierul cu legea și citiți articolul citat. Spune exact ce afirmă răspunsul?

Termenele: cinci zile lucrătoare, treizeci de zile. Le comparați cu textul.

Locurile marcate "de completat": autoritatea competentă, numărul de înregistrare. Le completați voi, inclusiv numele petiționarului, pe care îl puneți înapoi doar în documentul final.

Și tonul: nu promite nimic ce instituția nu poate garanta, de tipul "vom rezolva cât mai curând".

Observați că lista din instrucțiuni, "de verificat de redactor", vă ajută exact cu asta.
-->

---
kicker: Proiecte
---

# Un proiect nu e un loc mai sigur

<div class="grid grid-cols-2 gap-x-10 gap-y-2 text-lg">

<div>

- **Aceleași reguli pentru date** ca în orice conversație.
- **Doar fișiere** pe care ai voie să le folosești.

</div>

<div>

- **Atenție la partajare**: cine primește proiectul vede și fișierele.
- **Actualizează fișierele** când se schimbă legea.

</div>

</div>

<Callout type="warn" class="mt-6">
Dacă antrenarea pe conversații e activă în cont, se aplică și conținutului din proiect.
</Callout>

<!--
O neînțelegere frecventă: proiectul pare un spațiu privat, deci mai sigur. Nu e.

Fișierele din proiect pleacă pe aceleași servere ca orice conversație. Deci aceleași reguli de date. Dacă partajați proiectul cu un coleg, vede și fișierele. Iar când se modifică legea, înlocuiți fișierul, altfel asistentul va lucra corect după o lege veche.

Și dacă antrenarea pe conversații e pornită în cont, ea se aplică și aici. Încă un motiv s-o opriți.
-->

---
layout: section
number: '08'
---

# Cazuri reale

Sarcini de birou, de la cerere la verificare.

<!--
Ultimul capitol: câteva sarcini reale. Pentru fiecare vedem problema, cum o rezolvăm corect cu AI și ce verificăm.
-->

---
layout: split
kicker: Cazuri reale
ratio: 1/2
---

# Un ghid de 80 de pagini, rezumat

::left::

<UseCase>
<template #problem>

Colegii au nevoie de ideile principale, nu de tot ghidul.

</template>
<template #how>

Atașezi ghidul publicat, ca PDF cu text. Ceri o pagină, cu pagina sursă pentru fiecare idee.

</template>
<template #check>

Deschizi trei pagini indicate. Nimic adăugat din afara ghidului.

</template>
</UseCase>

::right::

<ChatWindow>
<ChatMsg from="you">

<span class="i-lucide-paperclip" /> *Ghid metodologic.pdf*

Rezumă ghidul pentru diriginți, într-o pagină: 7 idei practice, fiecare cu pagina din ghid. Nu adăuga nimic din afara documentului.

</ChatMsg>
</ChatWindow>

<!--
Primul caz. Ați primit un ghid metodologic de optzeci de pagini și trebuie să le prezentați colegilor ideile principale la ședința metodică.

E un caz ideal pentru AI: ghidul e public, deci nu sunt probleme de date. Îl atașați ca PDF cu text, nu scanat. Cereți o pagină, cu un număr limitat de idei și cu pagina sursă pentru fiecare.

Verificarea durează cinci minute: deschideți trei dintre paginile indicate și vedeți dacă ideea e acolo. Și citiți rezumatul cu o întrebare în minte: a adăugat ceva ce nu era în ghid?

Ați câștigat o oră de citit și scris, fără să pierdeți controlul asupra conținutului.
-->

---
layout: split
kicker: Cazuri reale
ratio: 1/2
---

# O recomandare, pe înțelesul părinților

::left::

<UseCase>
<template #problem>

Textul e scris pentru specialiști. Părintele nu înțelege ce are de făcut.

</template>
<template #how>

Lipești doar fragmentul, anonimizat. Ceri aceeași informație, în cuvinte simple.

</template>
<template #check>

Sensul a rămas același. Nimic atenuat, nimic adăugat.

</template>
</UseCase>

::right::

<ChatWindow>
<ChatMsg from="you">

Rescrie fragmentul de mai jos pentru un părinte fără pregătire de specialitate. Păstrează exact recomandările, nu adăuga altele. Maximum 120 de cuvinte.

</ChatMsg>
</ChatWindow>

<!--
Al doilea caz, foarte frecvent. Aveți o recomandare scrisă în limbaj de specialitate și un părinte care trebuie să înțeleagă ce are de făcut.

Aici datele sunt sensibile, deci lipiți doar fragmentul cu recomandările, fără nume, fără școală, fără diagnostic identificabil. Cereți aceeași informație în cuvinte simple și spuneți-i explicit să nu adauge recomandări noi.

Verificarea e cea mai importantă parte: comparați cele două texte frază cu frază. Simplificarea nu are voie să schimbe sensul. Uneori un "este necesar" devine "ar fi bine", iar asta schimbă tot.
-->

---
layout: split
kicker: Cazuri reale
ratio: 1/2
---

# 200 de răspunsuri dintr-un chestionar

::left::

<UseCase>
<template #problem>

Nimeni nu are timp să le citească și să le grupeze manual.

</template>
<template #how>

Exporți doar răspunsurile, fără nume. Ceri temele principale, cu 2 citate pentru fiecare.

</template>
<template #check>

Citatele există în fișier. Numărătorile le faci în Excel.

</template>
</UseCase>

::right::

<ChatWindow>
<ChatMsg from="you">

<span class="i-lucide-paperclip" /> *raspunsuri_chestionar.xlsx*

Grupează răspunsurile în 5-7 teme. Pentru fiecare temă: o frază de descriere și 2 citate exacte din fișier.

</ChatMsg>
</ChatWindow>

<!--
Al treilea caz: un chestionar pentru cadre didactice sau părinți, cu o întrebare deschisă și două sute de răspunsuri.

Asistentul e foarte bun la găsit teme în texte multe. Exportați doar coloana cu răspunsurile, fără nume și fără e-mailuri. Cereți temele și, pentru fiecare, citate exacte.

Două verificări. Citatele: căutați-le în fișier, cu Ctrl+F. Dacă un citat nu există, asistentul l-a compus, iar tema trebuie privită cu suspiciune. Și numerele: dacă vreți să spuneți "40% au menționat X", numărați voi în Excel. Vă amintiți regula: cifrele le calculați voi.
-->

---
layout: split
kicker: Cazuri reale
ratio: 1/2
---

# Un seminar, pregătit în jumătate de oră

::left::

<UseCase>
<template #problem>

Ai subiectul și timpul, dar pornești de la o pagină goală.

</template>
<template #how>

Ceri agenda și 3 studii de caz. Le folosești ca schelet, conținutul îl scrii tu.

</template>
<template #check>

Fiecare recomandare se potrivește cu ghidurile oficiale.

</template>
</UseCase>

::right::

<ChatWindow>
<ChatMsg from="you">

Pregătesc un seminar de 90 de minute despre prevenirea bullying-ului, pentru diriginții de gimnaziu. Propune agenda și 3 studii de caz scurte, fictive.

</ChatMsg>
</ChatWindow>

<!--
Al patrulea caz: pregătirea unui seminar. Știți subiectul, știți cât timp aveți, dar pornirea e cea mai grea.

Cereți o agendă și câteva studii de caz fictive. Observați cuvântul "fictive": nu folosiți cazuri reale din activitatea voastră.

Ce primiți e un schelet. Conținutul de specialitate îl scrieți și îl verificați voi, după ghidurile oficiale. Asistentul vă scutește de pagina goală, nu de expertiză.
-->

---
layout: split
kicker: Cazuri reale
ratio: 1/2
---

# Din notițe, un proces-verbal

::left::

<UseCase>
<template #problem>

Ai notițe în grabă și trebuie trimis azi un proces-verbal clar.

</template>
<template #how>

Notițele cu funcții, nu cu nume. Ceri tabelul: decizie, responsabil, termen.

</template>
<template #check>

Fiecare decizie a fost luată exact așa. Nimic adăugat.

</template>
</UseCase>

::right::

<ChatWindow>
<ChatMsg from="you">

Transformă notițele de mai jos într-un proces-verbal: participanți (doar funcțiile), subiecte discutate și un tabel cu decizie, responsabil, termen. Dacă un termen lipsește, scrie "nestabilit".

</ChatMsg>
</ChatWindow>

<!--
Ultimul caz: procesul-verbal. Ați luat notițe în grabă și trebuie trimis astăzi.

Înlocuiți numele cu funcțiile: "directorul adjunct", "psihologul". Cereți o structură clară, cu tabel de decizii. Și observați ultima frază din cerere: dacă un termen lipsește, scrie "nestabilit". Fără ea, asistentul ar completa singur o dată plauzibilă.

Verificarea: citiți fiecare decizie și întrebați-vă dacă așa s-a hotărât. Asistentul tinde să "îmbunătățească" deciziile, să le facă mai ferme sau mai complete decât au fost.
-->

---
layout: statement
kicker: Cazuri reale
---

# Nu-l folosi acolo unde e mai simplu fără

Un model de adresă existent se completează mai repede. Un tabel îl faci direct în Excel.

<!--
Și o observație pentru echilibru. Nu orice sarcină câștigă ceva cu AI.

Dacă aveți deja un model de adresă, îl completați mai repede decât îi explicați asistentului ce vreți. Dacă trebuie un tabel simplu, îl faceți direct în Excel.

Merită folosit acolo unde ați văzut în cazurile de mai devreme: mult text de citit, de rezumat sau de rescris, sau o pagină goală de pornit.
-->

---
layout: statement
kicker: Final
---

# Folosește-l des. Verifică de fiecare dată.

AI-ul scrie ciorna. Tu semnezi.

<!--
Închei cu îndemnul ăsta: folosiți-l. Pentru rezumate, pentru prima variantă a unui text, pentru a porni de la zero. Economisește timp real.

Și verificați de fiecare dată. AI-ul scrie ciorna. Voi semnați.

Mulțumesc.
-->
