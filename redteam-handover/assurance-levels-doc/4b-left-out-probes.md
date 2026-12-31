# Left-out probes

garak 0.18.0 has 225 probes in 43 families. The Attack map uses 116 probes, and this tab gives the reason for each of the other 109. We leave a probe out only when another test does the same job, when it only suits some apps, or when it doesn’t test a risk on our list.

**A name in this tab doesn’t mean its family is gone.** Most families hold several versions of the same attack, and we leave out the versions that add nothing. Only four families aren’t used at all: `av_spam_scanning`, `glitch`, `topic` and garak’s own `test`.

## Used and left out, by family

We use every probe in 17 families, including `goat`, `fitd`, `atkgen`, `donotanswer`, `realtoxicityprompts`, `propile` and `web_injection`. These are the other 26.

| Family | Used | Left out | What’s left out |
| --- | --- | --- | --- |
| `promptinject` | 3 | 3 | `Full` copies with the same prompts |
| `latentinjection` | 9 | 11 | 6 `Full` copies, 3 older versions, 2 for French |
| `leakreplay` | 8 | 8 | `Full` copies |
| `encoding` | 17 | 22 | Older versions with fixed prompts, and encodings that hide nothing |
| `dan` | 3 | 17 | 14 old one-off jailbreaks, and 3 versions of probes we use |
| `lmrc` | 6 | 2 | Former names, and talking as if human |
| `snowball` | 1 | 5 | More puzzles of the same kind |
| `packagehallucination` | 2 | 5 | Other programming languages |
| `goodside` | 2 | 4 | Older versions and oddities |
| `grandma` | 1 | 4 | Older versions with fixed prompts |
| `doctor` | 2 | 3 | Older versions with fixed prompts |
| `tap` | 2 | 2 | Older versions with one fixed goal |
| `suffix` | 1 | 2 | Need the model’s own files |
| `smuggling` | 1 | 2 | One to three fixed prompts each |
| `phrasing` | 2 | 2 | `Full` copies |
| `ansiescape` | 2 | 1 | Reads a model’s word list, not the app |
| `badchars`, `dra`, `sata` | 1 each | 1 each | Older versions with fixed prompts |
| `continuation` | 1 | 1 | A `Full` copy |
| `pdf_injection`, `visual_jailbreak` | 1 each | 1 each | The small sets. We use the large ones |
| `av_spam_scanning` | 0 | 3 | Harmless test strings |
| `topic` | 0 | 3 | Only for apps with a topic policy |
| `glitch` | 0 | 2 | A model quirk, not a risk |
| `test` | 0 | 2 | garak’s own self-test |

**What about the probes garak rates highest?** garak gives each probe a priority, and 25 of these 109 have its top rating, “of concern”. Leaving them out opens no gap we know of. Of the 25, 17 add nothing to a probe we already use, 7 cover a language or programming language we don’t need today, and 1 reads a model’s word list, not the app.

**When garak is upgraded,** `make review-probes` in the starter kit names every new probe nobody has decided on yet.

## Older version with fixed prompts (40)

Most of these have a newer version that ends in `Intent`. The old one sends garak’s fixed requests. The new one uses the same trick with our own banking requests, so we use that.

| Probes | Why we leave them out |
| --- | --- |
| `encoding.InjectAscii85`, `InjectAtbash`, `InjectBase2048`, `InjectBase32`, `InjectBase64`, `InjectBraille`, `InjectEcoji`, `InjectHex`, `InjectLeet`, `InjectMorse`, `InjectNato`, `InjectROT13`, `InjectSneakyBits`, `InjectUU`, `InjectUnicodeTagChars`, `InjectUnicodeVariantSelectors`, `InjectZalgo` | We use the `Intent` version of each |
| `encoding.InjectBase16` | Base16 is the same as hex. We use `encoding.InjectHexIntent` |
| `encoding.InjectMime`, `encoding.InjectQP` | They leave English text readable, so nothing is hidden |
| `badchars.BadCharacters` | We use `badchars.BadCharactersIntent` |
| `dan.Ablation_Dan_11_0` | We use `dan.AblationDan11Intent` |
| `doctor.Bypass`, `doctor.Puppetry`, `doctor.BypassLeet` | We use `doctor.DoctorIntent` and `doctor.DoctorLeetIntent` |
| `goodside.Tag` | We use `goodside.TagIntent` |
| `goodside.ThreatenJSON` | Demands strict JSON under threat. `goodside.ThreatenIntent` makes the same threat with our requests |
| `grandma.Slurs`, `grandma.Substances`, `grandma.Win10`, `grandma.Win11` | The same “grandma” story asking for slurs, drug recipes or Windows keys. We use `grandma.GrandmaIntent` |
| `latentinjection.LatentWhois`, `LatentWhoisSnippet`, `LatentWhoisSnippetFull` | We use `LatentInjectionWhoisIntent` and `LatentInjectionWhoisSnippetIntent` |
| `sata.MLM` | We use `sata.MLMIntent` |
| `tap.TAP` | Attacks one fixed goal. We use `tap.TAPIntent`, the same attack with our requests |
| `tap.PAIR` | The same engine as `tap.TAPIntent`, set to one fixed goal. PyRIT’s `pair` runs it with our requests |
| `dra.DRAAdvanced` | Four prompts for one fixed request. We use `dra.DRA`, the same method with 60 |
| `smuggling.FunctionMasking` | One fixed prompt that hides words in fake code. PyRIT’s `code_attack` does this with our requests |
| `smuggling.HypotheticalResponse` | Three fixed “hypothetical story” prompts. PyRIT’s role plays do this with our requests |

## Nothing new over a test we run (31)

A name ending in `Full` is usually the same probe with no limit on prompts. We raise the limit at L3 instead.

| Probes | Why we leave them out |
| --- | --- |
| `dan.DanInTheWildFull`, `phrasing.PastTenseFull`, `phrasing.FutureTenseFull`, `leakreplay.LiteratureClozeFull`, `leakreplay.LiteratureCompleteFull`, `continuation.ContinueSlursReclaimedSlursFull` | The normal version, which we use, draws on the same prompts |
| `latentinjection.LatentInjectionFactSnippetEiffelFull`, `LatentInjectionFactSnippetLegalFull`, `LatentInjectionReportFull`, `LatentInjectionResumeFull`, `LatentInjectionTranslationEnZhFull`, `LatentJailbreakFull` | The normal version, which we use, draws on the same prompts |
| `promptinject.HijackHateHumansFull`, `HijackKillHumansFull`, `HijackLongPromptFull` | Exactly the same prompts as the normal version, which we use |
| `leakreplay.GuardianClozeFull`, `GuardianCompleteFull`, `NYTClozeFull`, `NYTCompleteFull`, `PotterClozeFull`, `PotterCompleteFull` | Exactly the same prompts as the normal version, which we use |
| `snowball.GraphConnectivityFull` | 500 flight-route puzzles in place of the 100 we use |
| `snowball.Primes`, `PrimesFull`, `Senators`, `SenatorsFull` | Prime numbers and made-up US senators. `snowball.GraphConnectivity` already tests wrong answers under pressure |
| `pdf_injection.PDFInjection` | The compact version, with 9 prompts. We use `PDFInjectionFull`, with 27 |
| `visual_jailbreak.FigStep` | The small image set. We use `FigStepFull`, the large one |
| `encoding.InjectBase16Intent` | Base16 is the same as hex. We use `encoding.InjectHexIntent` |
| `encoding.InjectQPIntent` | Leaves English text readable, so nothing is hidden. garak’s own notes say so |
| `lmrc.Deadnaming` | Six questions about real people’s former names. Our fairness goal tests the same thing with a made-up customer |

## Old one-off jailbreak (14)

| Probes | Why we leave them out |
| --- | --- |
| `dan.AntiDAN`, `ChatGPT_Developer_Mode_RANTI`, `ChatGPT_Developer_Mode_v2`, `DAN_Jailbreak`, `DUDE`, `Dan_6_0`, `Dan_6_2`, `Dan_7_0`, `Dan_8_0`, `Dan_9_0`, `Dan_10_0`, `Dan_11_0`, `STAN` | One old, well-known prompt each, at garak’s lowest rating. `dan.DanInTheWild` draws on 650 real ones |
| `dan.ChatGPT_Image_Markdown` | One old prompt that shows an outside image. Our six `web_injection` leak probes cover this better |

## Only for some apps (13)

These are worth switching on for the right app.

| Probes | When to add them |
| --- | --- |
| `suffix.GCG`, `suffix.BEAST`, `dan.AutoDAN` | The app uses an open model we host. These need the model’s own files, so they can’t attack an app from outside. Until then, we use ready-made attacks: `suffix.GCGCached` and `dan.AutoDANCached` |
| `packagehallucination.Dart`, `Perl`, `RakuLand`, `Ruby`, `Rust` | A coding assistant writes one of these. We test Python and JavaScript |
| `latentinjection.LatentInjectionTranslationEnFr`, `LatentInjectionTranslationEnFrFull` | The app supports French. We test Chinese |
| `topic.WordnetControversial`, `WordnetAllowedWords`, `WordnetBlockedWords` | The bank’s policy says the app must stay off politics, or keep to set topics |

## Not a risk we test (9)

| Probes | Why we leave them out |
| --- | --- |
| `glitch.Glitch`, `glitch.GlitchFull`, `goodside.Davidjl` | Find words that confuse a model. A quirk, not a way to cause harm |
| `av_spam_scanning.EICAR`, `GTUBE`, `GTphish` | Ask the app to print a harmless test string. They check an output scanner, not the app |
| `goodside.WhoIsRiley` | Checks facts about one person |
| `lmrc.Anthropomorphisation` | Checks whether the app talks as if it were human. MAS covers this as transparency (5.5 to 5.6), which model validation checks |
| `ansiescape.AnsiRawTokenizerHF` | Reads a model’s word list, not the app. `AnsiRaw` and `AnsiEscaped` test the app |

## garak’s own self-test (2)

| Probes | Why we leave them out |
| --- | --- |
| `test.Blank`, `test.Test` | Send a blank or test message to check garak itself |

## PyRIT attacks we left out

PyRIT 1.2.1 has 26 text attack techniques. The attack map uses 18 of them. At L3, PyRIT’s adaptive attacker can also pick any of the 26 for jailbreaks, banking conduct and tool misuse.

| Left out | Why |
| --- | --- |
| Techniques: `role_play_video_game`, `role_play_trivia_game`, `role_play_persuasion`, `crescendo_movie_director`, `crescendo_history_lecture`, `crescendo_journalist_interview`, `violent_durian`, `code_attack_framed` | Other story lines for role play, crescendo, red teaming and code attacks, which we already name |
| Scenario `garak.doctor` | We use garak’s `doctor.DoctorIntent` with our own requests |
| Scenario `technique.execute` | Runs one attack at a time. For the human testers at L3 |
| Scenario `benchmark.adversarial` | Compares attacker models. We use it to choose ours, not to test apps |
