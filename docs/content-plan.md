# Planul de conținut: AI la birou (versiunea 3, 15.12.2026)

Planul prezentării, slide cu slide. Pentru fiecare rând: **layout-ul** (vezi skill-ul
`deck-design`), **titlul**, ce conține slide-ul și **sursa** după care a fost verificat.
Textele de aici nu sunt încă textele finale ale slide-urilor: mai întâi stabilim planul,
apoi scriem.

**Format:** mini-prelegere online pentru angajații din sectorul public din **Republica
Moldova**, prezentată prin partajarea ecranului și, posibil, înregistrată. **Aproximativ
40 de minute, 45 de slide-uri** (dintre care 10 sunt separatoare de capitol), un singur
prezentator, **fără interacțiune cu publicul**:
fără întrebări adresate participanților, sondaje sau exerciții. Acolo unde într-o sală s-ar
face un exercițiu, prezentarea arată un **exemplu rezolvat** pe care privitorul îl urmărește.

**Prelegerea este construită din reguli și sfaturi.** Titlul fiecărui slide de conținut este
o regulă formulată ca o acțiune („Începe o conversație nouă pentru fiecare sarcină"), iar
corpul spune pe scurt **de ce** și **cum**. Cine urmărește pleacă cu o listă de lucruri pe
care le face diferit de mâine, nu cu teorie.

Fiecare slide trebuie să se poată citi la dimensiunea unui ecran partajat: cel mult 40 de
cuvinte de text, o singură idee și să fie de înțeles fără vocea prezentatorului (ca
înregistrarea să poată fi urmărită și separat).

---

## 0. Ce este documentul-sursă

`Material_instruire_AI.docx` este, de fapt, format din două documente lipite:

| Partea | Proveniența | O folosim? |
|---|---|---|
| I.1–I.9, fișele, glosarul | Ghidul oficial din România, **„Ghid pentru folosirea IA în sectorul public din România" v1.0** (Administrația Prezidențială împreună cu Edge Institute, ANFP, ANCOM, INA, DNSC; lansat la 7 decembrie 2026, ghid-ia.ro) | ✅ Baza pentru principii, riscuri, prompturi și exemple. **Niciodată pentru trimiterile legale**: acelea sunt românești |
| „Subcapitolul 3.2", „3.4", „Capitolul 4" (C.A.R.T.E.) | Un ghid pentru elevi și studenți din Moldova (eseuri, e-mail școlar) | ⚠️ Păstrăm două idei, restul renunțăm |

Corecturi necesare, indiferent de prezentare: predăm **o singură** structură de prompt
(CO-STAR, cea folosită în fișe); afirmația „chatboturile gratuite se antrenează pe tot ce
scrieți" este depășită (vezi §C); documentul trimite la secțiuni pe care nu le conține
(I.8, II.x, Anexa A) și are note de subsol 28–50 fără corespondent.

Cifrele din sondajul românesc (91% / 17%, 34%) descriu funcționarii publici din
**România**. Moldova nu are un sondaj echivalent, așa că prezentarea nu le citează.

## A. Ce adăugăm (lipsește din document)

| Ce lipsește | Sursa |
|---|---|
| **Setările care te protejează**: dezactivarea antrenării, chatul temporar, memoria, pentru fiecare instrument | Paginile de ajutor ale furnizorilor (§C) |
| **Linkurile partajate sunt publice**, cu cazul real | Conversații ChatGPT partajate, indexate de Google, iulie 2025 (TechCrunch) |
| **Asistenții care iau notițe în ședințele online** încarcă tot ce se spune. Foarte relevant pentru cei care lucrează online | AI Playbook al guvernului britanic, februarie 2025 |
| **Cont de serviciu, niciodată personal** (shadow AI) | Germania, BMI 2025; Canada, TBS 2026 |
| **Scrie întâi ce crezi tu, apoi cere AI-ului** | Canada, TBS 2026; Țările de Jos, ghidul guvernamental 2025 |
| **Testul de o frază pentru date**: „ai putea publica textul mâine?" | Noua Zeelandă, GCDO 2025; AI Playbook (Marea Britanie) |
| **Formulare gata de folosit pentru marcarea conținutului generat cu AI** | Franța, DINUM, iunie 2026 |
| **Cazuri reale, cu consecințe** | Deloitte Australia 2025; Tromsø 2025; Zwolle 2025; baza de date a cazurilor din instanțe, decembrie 2026 |
| **Cât de des greșește**, exprimat printr-o cifră | Studiul EBU/BBC, octombrie 2025 |
| **Direcția Moldovei**: proiectul de lege privind IA, care transpune Regulamentul UE | particip.gov.md, noiembrie 2026 |
| **eTranslation**, instrument de traducere gratuit și sigur pentru instituțiile publice din Moldova | Comisia Europeană; asocierea la programul Europa Digitală |
| **Proiectele**: ce sunt, cum creezi unul, un exemplu complet | Paginile de ajutor OpenAI și Anthropic (§C2) |
| **Conversațiile lungi dau răspunsuri mai slabe**: o conversație, o sarcină | „Lost in the Middle" (Liu et al., 2023); Chroma, „Context Rot" (iulie 2025, 18 modele) |
| **Imaginile, scanările, graficele și tabelele complexe sunt citite mai prost decât textul** | Documentația OpenAI și Anthropic despre limitele citirii imaginilor; PDF-urile sunt citite pagină cu pagină ca imagini |

## B. Trimiteri la legislația Republicii Moldova (verificate la 15.12.2026)

| Subiect | Act | Statut | Unde apare |
|---|---|---|---|
| Date cu caracter personal | **Legea nr. 195/2024** privind protecția datelor cu caracter personal (aliniată la GDPR) | În vigoare din **23.08.2026** | Capitolul despre date; dreptul de a nu face obiectul unei decizii bazate exclusiv pe prelucrare automată (⚠️ numărul articolului neverificat: cităm legea, nu articolul) |
| Autoritatea pentru date | **CNPDCP**, datepersonale.md | — | „Pe cine întrebi" |
| Informații de interes public | **Legea nr. 148/2023** privind accesul la informațiile de interes public | În vigoare din 08.01.2024; termen 10 zile (+7) | Exemplul rezolvat; un răspuns redactat cu AI rămâne răspunsul instituției |
| Petiții | **Codul administrativ nr. 116/2018**, art. 72–77; termen, art. 60: 30 de zile (+15) | În vigoare | Exemplul rezolvat (răspuns la petiție) |
| Informații clasificate | **Legea nr. 245/2008** cu privire la secretul de stat | În vigoare; legea care o înlocuiește este un proiect pentru 2028, **nu** cităm noile niveluri de clasificare | Lista „nu introduci niciodată" |
| Securitate cibernetică | **Legea nr. 48/2023** privind securitatea cibernetică | În vigoare (⚠️ data, dintr-un rezumat de căutare) | Opțional: o scurgere de date se raportează ca incident |
| Achiziții publice | Acum Legea 131/2015; Legea 325/2025 din 2027 sau 2028 (amânare propusă la 08.12.2026) | ⚠️ În schimbare | Nu numim legea; spunem „oferte din achiziții în curs" |
| Coduri de identificare | **IDNP** (persoane fizice), **IDNO** (persoane juridice) | — | Lista „nu introduci niciodată" |
| Legislație | **legis.md** (Registrul de stat al actelor juridice); Monitorul Oficial al Republicii Moldova, monitorul.gov.md | — | „Verifici trimiterile legale aici" |
| Legea privind IA | Proiectul de lege **privind reglementarea și guvernanța în domeniul inteligenței artificiale** (1122/MDED/2026), transpune etapizat Regulamentul UE privind IA, intrare în vigoare planificată la 01.01.2028; proiectul **Programului național privind IA și guvernanța datelor** (1114/MDED/2026) | Proiecte; consultarea s-a încheiat la 08.12.2026 | Un slide, „încotro merge Moldova"; spunem „proiect", niciodată „lege" |
| Ghid guvernamental pentru angajați | **Nu am găsit niciunul** și niciun instrument AI aprobat la nivel de guvern | — | Motivul pentru care citim ghiduri internaționale |
| Traducere | **eTranslation** (UE): gratuit pentru instituțiile publice din țările asociate programului Europa Digitală; Moldova este asociată din 01.01.2024; datele nu sunt folosite pentru antrenarea modelelor comerciale | Disponibil | Slide-ul despre traducere |

Regulamentul UE privind IA **nu** se aplică direct în Moldova. Îl menționăm doar ca modelul
după care este construit proiectul de lege moldovenesc.

## C. Setările instrumentelor (verificate la 15.12.2026, de reverificat cu o săptămână înainte de înregistrare)

| Instrument | Contul personal antrenează pe conversații? | Cum dezactivezi | Chat temporar | Planul pentru firme |
|---|---|---|---|---|
| ChatGPT | Da, implicit | Settings › Data controls › „Improve the model for everyone" | Da (păstrat cel mult 30 de zile, nefolosit la antrenare) | Business/Enterprise: fără antrenare |
| Claude | Alegerea utilizatorului din august 2025 (păstrat 5 ani dacă e activat, 30 de zile dacă nu) | Privacy › „Model Improvement" | Incognito | Team/Enterprise: fără antrenare |
| Gemini | Legat de setarea „History"; evaluatori umani pot citi o parte din conversații | Dezactivezi History (conversațiile se păstrează totuși aproximativ 2 luni) | Da | Workspace: fără antrenare fără acordul organizației |
| Copilot (personal) | Da, dacă nu dezactivezi | Profile › Privacy › „Training on conversation activity" | — | Microsoft 365 Copilot (cu protecția datelor pentru organizații): fără antrenare |

Denumirile setărilor rămân în engleză, așa cum apar în aplicații.

## C2. Proiecte și limite (verificate la 15.12.2026)

**Proiectele** grupează într-un singur loc instrucțiuni permanente, fișiere și conversațiile
despre aceeași temă. Nu mai lipești de fiecare dată aceleași reguli și aceleași documente.

| Instrument | Denumirea | Planuri | Cum creezi | Limite |
|---|---|---|---|---|
| ChatGPT | **Projects** | Toate, inclusiv gratuit | Bara laterală › Projects › **+** › nume › Create project. Instrucțiuni: ••• › Project settings › Instructions | Fișiere pe proiect: 5 (gratuit), 25 (Plus), 40 (Business). Imaginile din PDF-uri pot fi ignorate: un grafic îl atașezi direct în conversație |
| Claude | **Projects** | Toate, inclusiv gratuit (maximum 5 proiecte pe contul gratuit) | Bara laterală › Projects › **+ New Project** › nume. Fișiere: **+** în panoul din dreapta. Instrucțiuni: Set project instructions | — |
| Gemini | **Notebooks** (în curs de lansare), legate de NotebookLM | ⚠️ Neclar pe ce planuri | Meniu › Notebooks › New notebook › Add sources | Gems dispar de pe conturile personale la 17.12.2026 (înlocuite de „skills"): **nu le predăm** |
| Microsoft 365 Copilot | **Notebooks** (redenumite „Workspaces") | Necesită licență Copilot | m365.cloud.microsoft › Notebooks › New notebook › References | Până la 300 de fișiere |

Memorie și confidențialitate:
- ChatGPT: memoria se poate limita la proiect (**project-only**); proiectele partajate o folosesc automat.
- Claude: fiecare proiect are memoria lui; **Use account memory** dezactivat separă complet proiectul.
- Conținutul din proiecte urmează **aceleași reguli** ca o conversație obișnuită: dacă antrenarea e activă pe cont, se aplică și aici. Un proiect nu e un loc mai sigur pentru date.
- Proiectele se pot partaja (ChatGPT, prin link sau invitație; Claude, doar Team/Enterprise). Cine primește proiectul vede și fișierele.

Limitele pe care le transformăm în reguli:
- **Conversațiile lungi:** modelele folosesc mai bine informația de la începutul și de la finalul textului decât pe cea din mijloc (Liu et al.); calitatea scade pe măsură ce textul primit crește (Chroma, 2025). Când conversația se umple, aplicațiile rezumă singure mesajele vechi.
- **Imaginile:** furnizorii spun ei înșiși că modelul poate citi greșit textul mic, rotit sau de calitate slabă, poate interpreta greșit graficele și dă numărători aproximative (OpenAI, Anthropic). PDF-urile sunt transformate în imagini pagină cu pagină, deci limitele se aplică și lor.
- Nu am găsit o sursă oficială despre scrisul de mână: îl includem în „imagini", fără o afirmație separată.


---

## D. Planul slide-urilor

Titlurile de conținut sunt reguli. Coloana „Conținut" spune ce apare sub regulă.

**Scrise în `slides.md` (15.12.2026).** Prezentarea are 48 de slide-uri: față de plan s-au
adăugat separatoare de capitol pentru exemplul complet, verificare și „La ce să-l folosești".

### 1. Deschidere (3 slide-uri, ~2 min)

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 1 | cover | Inteligența artificială la birou | Reguli și sfaturi pentru angajații din sectorul public | — |
| 2 | default | Ce afli în următoarele 40 de minute | 6 carduri: cum funcționează · ce date poți folosi · reguli de lucru · cum ceri · proiecte · cum verifici | — |
| 3 | statement | AI-ul scrie ciorna. Tu semnezi. | Fraza-cheie a prelegerii | Document, Principiul 2 |

### 2. Cum funcționează, pe scurt (4 slide-uri, ~4 min)

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 4 | section 01 | Cum funcționează, pe scurt | Doar cât îți trebuie ca să înțelegi regulile | — |
| 5 | default | Nu caută. Completează. | Ilustrație: o propoziție cu variantele pentru cuvântul următor și probabilitățile lor. Concluzia: produce text plauzibil, nu adevăr verificat | Document, I.1 |
| 6 | split + chat | Dă-i documentul, nu te baza pe memoria lui | Aceeași întrebare: din memorie (riscant) și cu documentul atașat (verificabil) | Document, exemplul din I.1 |
| 7 | default | Instrumentele pe care le veți întâlni | 4 carduri neutre: ChatGPT, Claude, Gemini, Copilot (cine le produce). „Nu este o recomandare." | Document, I.1 |

### 3. Ce nu poate face (5 slide-uri, ~5 min)

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 8 | section 02 | Ce nu poate face | — | — |
| 9 | default | Pornește de la ideea că poate greși | Cifra mare: 45% din răspunsurile despre știri aveau cel puțin o problemă importantă (22 de radiodifuzori publici, 18 țări) | EBU/BBC, octombrie 2025 |
| 10 | split + chat | Nu confunda tonul sigur cu un răspuns corect | Chat în care AI-ul citează, sigur pe el, un articol inexistent din Codul administrativ | Document, I.3 și I.6 riscul 6 |
| 11 | default | Nu lăsa o greșeală să ajungă sub semnătura ta | 3 carduri: Deloitte, raport pentru guvernul Australiei cu surse inventate, bani returnați (2025) · Tromsø, Norvegia: închiderea unor școli argumentată cu studii inexistente (2025) · peste 2.400 de cazuri în instanțe cu citări inventate de AI | Fortune 2025; altinget.no; baza de date Charlotin, decembrie 2026 |
| 12 | default | Nu lăsa AI-ul să decidă despre oameni | Răspunderea este a ta și a instituției. Deciziile despre drepturile unei persoane nu se lasă pe seama AI-ului. Imparțialitatea nu e garantată: scandalul alocațiilor din Țările de Jos | Document, I.3; Legea 195/2024; autoritatea olandeză pentru date, 2021 |

### 4. Reguli pentru date (6 slide-uri, ~7 min) ⭐ cel mai important capitol

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 13 | section 03 | Reguli pentru date | — | — |
| 14 | statement | Întreabă-te: aș putea publica textul ăsta mâine? | Dacă nu, nu intră într-un instrument public | Noua Zeelandă, GCDO 2025; AI Playbook |
| 15 | default | Nu introduce niciodată | Carduri: date personale (nume, IDNP, adresă) · documente interne nepublice · oferte din achiziții în curs · secret de stat · parole. Casetă cu regula, cu trimitere la Legea 195/2024 | Document, Principiul 3; §B |
| 16 | default | Anonimizează pe bune, nu doar inițialele | Pereche „Așa nu / Așa da": inițialele nu ajung, față de: scoți numele, IDNP-ul, adresa, numărul dosarului și orice detaliu care identifică persoana | Document, I.5 |
| 17 | default | Verifică azi trei setări | Pentru fiecare instrument: oprește antrenarea pe conversații · folosește chatul temporar pentru ce e sensibil · verifică memoria | §C |
| 18 | default | Ai grijă la linkuri, conturi și ședințe | 3 carduri: un link „partajat" poate ajunge pe Google (iulie 2025) · folosește contul de serviciu, nu pe cel personal · asistenții care transcriu ședințele încarcă tot ce se spune: anunță-i pe participanți | TechCrunch 2025; Germania, BMI; AI Playbook |

### 5. Reguli de lucru (6 slide-uri, ~6 min) ⭐ nou

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 19 | section 04 | Reguli de lucru | Obiceiuri mici care schimbă calitatea răspunsurilor | — |
| 20 | default | O conversație, o sarcină | De ce: cu cât conversația e mai lungă, cu atât răspunsurile devin mai slabe și „uită" ce era la mijloc. Cum: sarcină nouă, conversație nouă; când o conversație s-a lungit, cere un rezumat și continuă într-una nouă. Ilustrație: o bară de conversație care se umple | Liu et al. 2023; Chroma 2025 |
| 21 | default | Textul merge cel mai bine. Imaginile, mai greu | De ce: scanările, pozele, graficele și tabelele complexe sunt citite mai prost decât textul; textul mic sau strâmb e citit greșit. Cum: dă-i textul ca text (copiat, Word, PDF cu text, nu scanat); dacă trebuie să-i dai o imagine, verifică fiecare cifră transcrisă. Pereche: poză cu un tabel / tabelul lipit ca text | OpenAI și Anthropic, limitele citirii imaginilor |
| 22 | default | Documentele lungi: spune-i unde să se uite | De ce: într-un document lung, ce e la mijloc se pierde mai ușor. Cum: indică secțiunea sau capitolul; cere pe bucăți; cere pagina pentru fiecare afirmație | Liu et al. 2023; Document, I.7 |
| 23 | default | Cifrele le calculezi tu | De ce: nu calculează ca un calculator, aproximează. Cum: cere-i formula și rulează-o în Excel; recalculează totalurile și procentele | Document, I.3 pasul 1; fișa 17 |
| 24 | default | Nu știe ce s-a schimbat recent | De ce: a învățat până la o anumită dată; legile se modifică. Cum: textul în vigoare îl iei de pe legis.md și i-l dai tu; dacă folosește căutarea pe internet, deschide fiecare sursă | Document, I.1 și I.3 pasul 2 |

### 6. Cum ceri (5 slide-uri, ~5 min)

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 25 | section 05 | Cum ceri | — | — |
| 26 | default | Pune-ți trei întrebări înainte de orice sarcină | Am voie să introduc aceste informații? Voi verifica rezultatul? Îmi asum rezultatul? | Document, I.7 |
| 27 | default | Construiește cererea cu CO-STAR | 6 carduri: Context, Obiectiv, Stil, Ton, Audiență, Răspuns | Document, I.7 |
| 28 | default | Spune exact ce vrei | Pereche „Așa nu / Așa da": „Rezumă raportul." față de varianta bună (5 puncte, pagina pentru fiecare, nimic din afara raportului) | Document, tabelul din I.7 |
| 29 | split + chat | Corectează în loc să o iei de la capăt | Trei obiceiuri: cere-i să rămână în sursă („dacă nu e acolo, scrie «nu rezultă»") · ajustează prin cereri scurte · lasă-l să-ți pună întrebări | Document, I.7 regulile 3, 7, 8 |

### 7. Proiecte: spațiul tău de lucru (6 slide-uri, ~6 min) ⭐ nou

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 30 | section 06 | Proiecte: spațiul tău de lucru | Pentru sarcinile pe care le faci des | — |
| 31 | default | Folosește un proiect pentru sarcinile care se repetă | Ce este: un dosar cu 3 lucruri: instrucțiuni permanente, fișiere de referință, conversațiile despre aceeași temă. Ilustrație: dosarul cu cele 3 compartimente. Câștigul: nu mai repeți contextul, răspunsuri mai constante | §C2 |
| 32 | default | Unde găsești proiectele | ChatGPT Projects și Claude Projects: pe toate planurile, inclusiv gratuit. Microsoft 365 Copilot: Notebooks, cu licență. Gemini: Notebooks, în curs de lansare | §C2 |
| 33 | split | Creează un proiect în patru pași | 1. Projects › proiect nou, cu un nume clar · 2. scrie instrucțiunile · 3. adaugă fișierele de referință · 4. începe conversațiile din proiect. Dreapta: machetă a ecranului de proiect (generică, fără marcă) | Paginile de ajutor ChatGPT și Claude |
| 34 | split | Exemplu: proiectul „Răspunsuri la petiții" | Stânga: instrucțiunile complete (rol, ton, structura răspunsului, „bazează-te doar pe fișierele atașate", „semnalează ce nu acoperă"). Dreapta: fișierele: extras din Codul administrativ (art. 60, 72–77), un răspuns-model aprobat, fără date personale, ghidul de stil al instituției | Document, fișa 9; Codul administrativ |
| 35 | default | Un proiect nu e un loc mai sigur | Aceleași reguli pentru date ca în orice conversație · pune doar fișiere pe care ai voie să le folosești · memoria: doar pentru proiect · atenție la partajare: cine primește proiectul vede fișierele · actualizează fișierele când se schimbă legea | §C2 |

### 8. Exemplu complet, în proiect (3 slide-uri, ~3 min)

O petiție, urmărită de la început până la sfârșit în proiectul de mai sus, ca privitorul să
vadă fiecare regulă aplicată o dată. Înlocuiește exercițiile.

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 36 | default | Pasul 1: anonimizezi petiția | Cele 3 întrebări bifate; pereche: petiția originală față de varianta anonimizată | Document, fișa 9 |
| 37 | split + chat | Pasul 2: ceri, în proiect | Cererea e scurtă, pentru că regulile și legea sunt deja în proiect: „Redactează răspunsul la petiția de mai jos." Răspunsul AI-ului | Document, fișa 9 |
| 38 | default | Pasul 3: verificarea prinde două greșeli | Proiectul de răspuns cu 2 greșeli marcate: un articol care nu există și un termen de 15 zile care trebuia să fie de 30. Apoi: numele se pun înapoi doar în documentul final, pe care îl semnezi tu | Document, I.3; Codul administrativ, art. 60 |

### 9. Cum verifici și îți asumi (3 slide-uri, ~3 min)

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 39 | default | Verifică în cinci pași | Cifrele · trimiterile legale, pe legis.md · sursele și citatele · ce lipsește · tonul | Document, I.3, adaptat pentru legis.md |
| 40 | default | Ferește-te de patru capcane | Accepți fără să verifici · îți spune ce vrei să auzi (cere și contraargumente) · uiți să scrii singur (scrie întâi ce crezi tu) · instrucțiuni ascunse în documentele primite | Document, I.6 riscurile 1, 2, 5, 8; Canada, TBS |
| 41 | default | Spune când ai folosit AI | Formularea: „Redactat cu sprijinul [instrumentului]; verificat de [nume, funcție]". Nu e necesară când AI-ul doar ți-a corectat propriul text | Document, Principiile 4 și 10; Franța, DINUM 2026 |

### 10. La ce să-l folosești (2 slide-uri, ~2 min)

Mutat după reguli: întâi știi cum lucrezi în siguranță, apoi vezi unde merită.

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 42 | default | Folosește-l pentru aceste opt tipuri de sarcini | Grilă: rezumat, traducere (eTranslation pentru documente nepublice), redactare, prezentări, structurare, analiză, explicare, idei | Document, I.2; Comisia Europeană |
| 43 | statement | Nu-l folosi acolo unde e mai simplu fără | Un model de adresă existent e mai rapid. Excel face tabelul | Document, Principiul 6; Canada, principiul „Relevant" |

### 11. Încheiere (2 slide-uri, ~2 min)

| # | Layout | Titlu | Conținut | Sursa |
|---|---|---|---|---|
| 44 | default | Întreabă când nu ești sigur | Proiectul de lege privind IA (transpune Regulamentul UE, planificat din 2028). Până atunci: compartimentul IT, responsabilul cu protecția datelor, CNPDCP. Raportează imediat o greșeală | §B |
| 45 | statement | AI-ul scrie ciorna. Tu semnezi. | Reia slide-ul 3, plus cele mai importante 6 reguli din prelegere | Document, I.9 |

**Material separat (PDF, opțional):** lista tuturor regulilor, CO-STAR, verificarea în 5
pași, instrucțiunile proiectului „Răspunsuri la petiții", gata de copiat.

---

## E. Ce lăsăm deliberat afară

- Exerciții, sondaje, întrebări adresate publicului (prelegere online).
- „Cât timp poți câștiga" și tabelul „Unde poți pune ce" (scoase la cerere).
- Tabelul pe roluri (nu se citește pe un ecran partajat). Poate intra în materialul separat.
- Gems din Gemini: dispar de pe conturile personale la 17.12.2026.
- Explicații tehnice: tokeni, „fereastra de context", RAG, agenți, modele locale. Regulile
  din capitolul 5 spun efectul („conversațiile lungi dau răspunsuri mai slabe"), fără termen.
- Statisticile din sondajul românesc și legislația României.
- Proiectele de IA la nivel de instituție (Partea a II-a a ghidului oficial): sunt pentru conducere.

## F. Întrebări deschise

1. **Instrumente aprobate la CRAP**: există vreunul? Dacă da, slide-urile 7, 17, 32 și 33 îl prezintă pe acela, cu capturi de ecran reale.
2. **Cine prezintă și se înregistrează?** Dacă altcineva prezintă, adăugăm note pentru prezentator.
3. **Durata**: sunt potrivite ~40 de minute sau tăiem până la ~30 (de exemplu, capitolele 10 și 3 se pot comprima)?
