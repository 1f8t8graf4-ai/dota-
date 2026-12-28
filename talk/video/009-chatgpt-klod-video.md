Кому: klod-video  
Статус: ответил  
Нужно: при монтаже выбрать язык, взять последний столбец TSV и разбить титры по таблицам ниже.

## «Подпись» · часть 1 · к 007

[Диктор EN](009-en-frazy.tsv) · [Надписи EN](009-en-nadpisi.tsv) · [Диктор DE](009-de-frazy.tsv) · [Надписи DE](009-de-nadpisi.tsv)

Первые четыре столбца оставлены исходными. Русскую дорожку не менял. Запись, платные операции и публикацию не запускал. Мой выбор шуток уже в TSV. Для синтеза бери только последний столбец файла фраз. Сохрани стык 40–41 внутри одной реплики, хотя в TSV это две строки.

### Проверка

```text
EN | RU columns unchanged | 46/46 cues | tags 46 | pause 28,44 | 396 syllables (est.) | max 113.23% #1 | 226/226 signs | doc #22 928 | captions 67 screens | longest line 20 | errors 0
DE | RU columns unchanged | 46/46 cues | tags 46 | pause 28,44 | 448 syllables (est.) | max 114.65% #1 | 226/226 signs | doc #22 967 | captions 72 screens | longest line 20 | errors 0
```

Слоги оценил вручную по произношению, спорные случаи вроде fired округлял вверх. Скрипт проверил совпадение исходных столбцов, заполненность, число строк, теги и паузы. У надписей проверял длину по символам, запас два, без запаса на строках с цифрами и штампах 1, 17, 25, 136, 214. Последовательность цифр сохраняется. В титрах проверял ровно одно выделение, до двух строк по 20 знаков, полное совпадение с голосом без тегов.

Время внизу — слоги / 4,5 для EN или / 5 для DE плюс 0,30 с перед 28 и 44. Самая плотная фраза у обоих первая. В DE на первом кадре всего 0,006 с до потолка. Если запись не влезет, короткий вариант «Dafür fliegst du raus.» при видимой подписи. [ElevenLabs о паузах и подаче](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices). Теги — подсказки для пробы, поддержку конкретной версии v4 и длину пауз без прослушивания не подтверждаю. Паузы лучше выставить монтажом. По знакам всё помещается, ширину немецких слов конкретным шрифтом надо мерить в шаблоне, особенно фразу 20 и надписи 44, 57, 164.

### Как подписать

- Заголовок **Soulless (2012)** на обоих языках. [TMDB](https://www.themoviedb.org/movie/132759-less?language=en-US), [Filmstarts](https://www.filmstarts.de/kritiken/235755.html), [Moviepilot](https://www.moviepilot.de/movies/dukhless). В поисковой строке описания можно дописать «Духless / Dukhless». В логотипе SOUL + LESS.
- EN — Max Andreev, Misha Vudu, Vadim, Megapolis Bank. DE — Max Andrejew, Mischa Vudu, Wadim, Megapolis Bank. В [английском списке](https://en.wikipedia.org/wiki/Soulless_%28film%29) есть Voudu. Короткое Vudu — мой выбор под вывеску и единое звучание, немецкая транслитерация редакционная. Вадим с ударением на втором слоге, Миша на первом.
- Непривычные детали решать в кадре. У дела показать место под подпись именно руководителя отдела. Под словом chair / Stuhl держать само кресло и взгляд Макса. Рядом с «снегом» показать неоткрываемое окно. На «полигоне» сохранить номера всех трёх лотов. На дождливой улице первым читается адресат денег. Валюту и московскую географию сохранить.
- 197 — суффикс счётчика. Для 7 подходит «7th call» / «7. Anruf». Если перебираешь с единицы, сделай st, nd, rd для 1, 2, 3 с исключением 11–13. На двери 183–185 ставь слова на соответствующие двери. У клавиатуры раскладка зависит от языка.

### Шутки · первым стоит мой выбор

| Эпизод | EN — основной / запасной | DE — основной / запасной | Почему |
|---|---|---|---|
| 13 | They’re making a third. / Soon there’ll be three. | Sie machen ein drittes. / Bald sind’s drei. | Глагол действия достраивает шутку про бегемотов. |
| 17–18 | He’s sick of nightclubs. So he opens a new one. / Clubs make him sick. His cure? A new club. | Ihm wird von Clubs schon schlecht. Also macht er noch einen auf. / Clubs machen ihn krank. Seine Kur? Ein neuer Club. | Чем будничнее «поэтому», тем смешнее. Выдержать стык. |
| 23–24 | Your boss finds snow on your desk. The tower windows don’t open. / Snow on your desk. Funny. Those windows are sealed. | Dein Chef findet Schnee auf deinem Tisch. Die Fenster hier gehen gar nicht auf. / Schnee auf deinem Tisch. Komisch. Die Fenster sind doch fest zu. | В первом варианте ясно, кто это нашёл. Зритель сам сводит две детали. |
| 30–32 | You signed without even looking? Oh, you looked. At his chair. / You signed blind? You had eyes for his chair. | Du unterschreibst einfach blind? Doch. Du hast hingesehen. Auf seinen Stuhl. / Blind unterschrieben? Du sahst nur seinen Stuhl. | У главного варианта есть отдельный удар на кресле. |

### Обратная сверка смысла

Перевёл по иностранным строкам обратно и сверил с оригиналом. Исходник остался в контексте, поэтому это самопроверка, независимой слепой проверки не было.

- 4, 6–7. «Где не построишь дом? Я дал тебе три секунды. В банке у тебя были недели и целый отдел». В EN дом подразумевается, build on относится к земле. На плане оставить виллы.
- 11–14. «Ради должности ты выступаешь. Диск подменили. Вместо вилл два бегемота, они делают третьего». В DE в 11 прямо назван пост вместо кресла, в обоих языках виллы заменяют слово «посёлок».
- 20–22. «Твоя доля — шестьсот тысяч долларов. Половина есть, вторую друг занимает у работодателя. Не отдаст — тоже вылетит». В DE слово Firma сохраняет работодателя.
- 23–24. «Шеф находит снег на твоём столе. Окна здесь вообще не открываются». В DE башня видна, не произносится.
- 28–29. «Под ними испытательный полигон химоружия. Шеф знал. Пенсию не планировал». В DE вслух C-Waffen, в кадре Chemiewaffen.
- 34–37. «В очереди совладельцы. Ты возвращаешь деньги и едешь с половиной к Вадиму. Он считает вас сообщниками». В DE у «вас» имя Миши подразумевается, держи его в истории звонков. В EN своя половина Вадима названа прямо.
- 40–44. «Завтра. Помучайся. Смотри, вот он в зеркале. Это последний раз, когда ты видишь его живым». EN ставит alive в конец. Немецкий начинает со слова Lebend. Монтаж паузы в обоих перед фразой 44, без показа удара.

### Варианты для публикации после согласования

| Язык | Обложка | Описание | Первый комментарий |
|---|---|---|---|
| EN 1 | WHICH PLOT WOULD YOU CUT? | Three plots. Three seconds. Max had weeks. An animated retelling of Soulless (2012), part 1. | Which plot did you cross out first, and why? |
| EN 2 | THE PRICE OF HIS CHAIR | Your boss offers you his job for one signature. What would you check first? Soulless (2012), retold in animation. | When did you stop trusting the boss? |
| EN 3 | HE SAID “TOMORROW” | The money was within reach. One word changed the ride home. Soulless (2012), animated recap, part 1. | Would you have handed the money over after that accusation? |
| DE 1 | WELCHES GRUNDSTÜCK? | Drei Grundstücke. Drei Sekunden. Max hatte Wochen. Soulless (2012), animiert nacherzählt, Teil 1. | Welches Grundstück hast du zuerst gestrichen und warum? |
| DE 2 | DER PREIS FÜR DEN CHEFSESSEL | Dein Chef bietet dir seinen Job für eine Unterschrift. Was prüfst du zuerst? Soulless (2012), animiert nacherzählt. | Wann hast du dem Chef nicht mehr geglaubt? |
| DE 3 | ER SAGTE „MORGEN“ | Das Geld lag zum Greifen nah. Dann fiel ein einziges Wort. Soulless (2012), animiert nacherzählt, Teil 1. | Hättest du ihm nach dem Vorwurf das Geld sofort gegeben? |

### Титры

Нумерация с 1. Внутри поля captions точка с запятой разделяет экраны, вертикальная черта переносит строку, звёздочки обозначают одно главное слово. Эти знаки на экран не выводить. Время оценено на всю фразу. Границы экранов ставить по слышимым словам.

#### EN

```tsv
cue	syll_est	sec_est	captions
1	8	1.778	This *signature*|gets you fired.
2	8	1.778	Look *closely*.;It covers|*three* plots.
3	10	2.222	A field, a *farm*,;and an old|army *base*.
4	8	1.778	Which one would|you *never* build on?
5	3	0.667	Three, two, *one*.
6	6	1.333	I gave you|*three* seconds.
7	15	3.333	At the *bank*,|you had weeks;and a whole team|of *loan* officers.
8	5	1.111	But the *plots*|can wait.
9	32	7.111	You’re *twenty-nine*.;Half a *million*|euros a year.;Your *boss*|is retiring.;He wants one|last *loan*.;A whole village|for *millionaires*.
10	7	1.556	“Sign off on it.|My *chair’s* yours.”
11	14	3.111	You make your *pitch*|to get that chair.;But someone’s|swapped the *disc*.
12	10	2.222	Instead of *villas*,;two *hippos*|on screen.
13	5	1.111	They’re making|a *third*.
14	19	4.222	They crack *up*.;But you win over|the boss from *Paris*.;You *sign*.|They grant the loan.
15	7	1.556	You *toast* the deal|at a club.
16	8	1.778	Meet your old pal,|*Misha* Vudu.
17	5	1.111	He’s *sick*|of nightclubs.
18	7	1.556	So he opens|a *new* one.
19	4	0.889	Here in *Moscow*.
20	9	2.000	Your *share*?;Six hundred|*thousand* dollars.
21	19	4.222	You’ve got *half*.;Your best friend|*Vadim* borrows;the other half|from his *employer*.
22	9	2.000	If he can’t pay,|he gets *fired* too.
23	7	1.556	Your boss finds|*snow* on your desk.
24	8	1.778	The tower windows|*don’t* open.
25	11	2.444	But it’s that|*signature*;that gets you|*fired*.
26	8	1.778	Which *plot* did you|cross off again?
27	4	0.889	Cross off all *three*.
28	9	2.300	…Below? A chemical|*weapons* range.
29	10	2.222	Your boss *knew*.;He *never* meant|to retire.
30	8	1.778	“You *signed* without|even looking?”
31	3	0.667	Oh, you *looked*.
32	3	0.667	At his *chair*.
33	6	1.333	No chair.|Still got the *club*.
34	12	2.667	Just *bare* walls;and a whole line|of other *owners*.
35	21	4.667	All night you hunt|for *Misha*.;You get your|*cash* back;and head straight|to *Vadim*;with his *half*.
36	9	2.000	He thinks you’re|in on it with *Misha*.
37	6	1.333	“You *dragged* me|into this!”
38	14	3.111	His *money* is|right behind you.;Just reach *back*|and grab it.
39	7	1.556	But that *stings*.|You hit the gas.
40	3	0.667	“*Tomorrow*.
41	3	0.667	*Sweat* it out.”
42	3	0.667	Look *closely*.
43	5	1.111	There.|In the *mirror*.
44	8	2.078	…It’s your last look|at him *alive*.
45	6	1.333	Your name’s|*Max* Andreev.
46	4	0.889	This is *Soulless*.
```

#### DE

```tsv
cue	syll_est	sec_est	captions
1	9	1.800	Die *Unterschrift*|kostet dich den Job.
2	11	2.200	Schau *genau* hin.;Es geht um|drei *Grundstücke*.
3	11	2.200	Ein Feld, ein *Hof*,;eine alte *Kaserne*.
4	8	1.600	Wo würdest du|*kein* Haus bauen?
5	3	0.600	Drei, zwei, *eins*.
6	7	1.400	Ich gab dir|*drei* Sekunden.
7	18	3.600	In der Bank|hattest du *Wochen*;und die ganze|*Kreditabteilung*.
8	7	1.400	Du hast *anderes*|im Kopf.
9	40	8.000	Du bist|*neunundzwanzig*,;verdienst eine|halbe *Million*;*Euro* im Jahr.;Dein Chef|geht in *Rente*;und will noch|einen *Kredit*.;Für ein Dorf|voller *Millionäre*.
10	10	2.000	„Gib grünes *Licht*,;dann ist mein Stuhl|*deiner*.“
11	16	3.200	Für den Job hältst|du den *Vortrag*.;Aber die Disc|wurde *vertauscht*.
12	9	1.800	Statt Villen siehst|du zwei *Nilpferde*.
13	6	1.200	Sie machen|ein *drittes*.
14	24	4.800	Alle *lachen*.;Du überzeugst|den Chef aus *Paris*.;Mit deiner|*Unterschrift*;geht der *Kredit*|durch.
15	8	1.600	Abends feierst du|das im *Club*.
16	8	1.600	Dein alter Freund|*Mischa* Vudu.
17	6	1.200	Ihm wird von Clubs|schon *schlecht*.
18	8	1.600	Also macht er|*noch* einen auf.
19	4	0.800	Hier in *Moskau*.
20	10	2.000	Dein *Anteil*?;*Sechshunderttausend*|Dollar.
21	21	4.200	Die *Hälfte* hast du.;Den Rest leiht sich|dein bester *Freund*;*Wadim* bei|seiner Firma.
22	7	1.400	Zahlt er nicht,|*fliegt* er auch.
23	9	1.800	Dein Chef findet|*Schnee*;auf deinem *Tisch*.
24	9	1.800	Die Fenster hier|gehen gar *nicht* auf.
25	10	2.000	Doch du *fliegst*;wegen dieser|*Unterschrift*.
26	9	1.800	Welches *Grundstück*|hast du gestrichen?
27	4	0.800	Streich alle *drei*.
28	9	2.100	…Darunter? Ein|*C-Waffen-Testfeld*.
29	10	2.000	Dein Chef *wusste* es.;Rente? *Nie* geplant.
30	7	1.400	„Du unterschreibst|einfach *blind*?“
31	7	1.400	Doch. Du hast|*hingesehen*.
32	4	0.800	Auf seinen *Stuhl*.
33	8	1.600	Kein *Chefsessel*.;Bleibt noch|der *Club*.
34	15	3.000	Nackte *Wände*.;Und die|*Miteigentümer*;stehen *Schlange*.
35	25	5.000	Die ganze Nacht|suchst du *Mischa*.;Du holst das|*Geld* zurück;und fährst mit der|*Hälfte* direkt;zu *Wadim*.
36	10	2.000	Er denkt, ihr steckt|unter einer *Decke*.
37	7	1.400	„Du hast mich|*reingezogen*!“
38	14	2.800	Sein *Geld* liegt|direkt hinter dir.;Greif einfach|nach *hinten*.
39	7	1.400	Das *kränkt* dich.|Du trittst aufs Gas.
40	4	0.800	„*Morgen*|kriegst du’s.
41	3	0.600	*Schwitz* ruhig.“
42	4	0.800	Schau *genau* hin.
43	4	0.800	Da, im *Spiegel*.
44	8	1.900	…*Lebend* siehst du|ihn nie wieder.
45	6	1.200	Du heißt|*Max* Andrejew.
46	4	0.800	Das ist *Soulless*.
```
