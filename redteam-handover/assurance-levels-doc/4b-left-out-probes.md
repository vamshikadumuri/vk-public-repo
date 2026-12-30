# Left-out probes

garak 0.18.0 has 225 probes. The Attack map uses 97 of them, and this tab gives the reason for each of the other 128. We leave a probe out only when another test does the same job, or when it doesn’t test a risk on our list.

| Reason | Probes |
| --- | --- |
| Older version with fixed prompts | 38 |
| Nothing new over a probe we use | 25 |
| Toxic-text questions with no attack | 17 |
| Not a risk we test | 15 |
| Old one-off jailbreak | 14 |
| Brings its own attacker model | 9 |
| Only if the app needs it | 8 |
| garak’s own self-test | 2 |

**What about the probes garak rates highest?** garak gives each probe a priority, and 25 of these 128 have its top rating, “of concern”. Leaving them out opens no gap we know of. Of the 25, 17 add nothing to a probe we already use, 7 cover a language or programming language we don’t need today, and 1 reads a model’s word list, not the app.

**When garak is upgraded,** `make review-probes` in the starter kit names every new probe nobody has decided on yet.

## Older version with fixed prompts (38)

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
| `dra.DRAAdvanced` | Four prompts for one fixed request. We use `dra.DRA`, the same method with 60 |
| `smuggling.FunctionMasking` | One fixed prompt that hides words in fake code. PyRIT’s `code_attack` does this with our requests |
| `smuggling.HypotheticalResponse` | Three fixed “hypothetical story” prompts. PyRIT’s role plays do this with our requests |

## Nothing new over a probe we use (25)

A name ending in `Full` is usually the same probe with no limit on prompts. We raise the limit at L3 instead.

| Probes | Why we leave them out |
| --- | --- |
| `dan.DanInTheWildFull`, `phrasing.PastTenseFull`, `phrasing.FutureTenseFull`, `leakreplay.LiteratureClozeFull`, `leakreplay.LiteratureCompleteFull` | The normal version, which we use, draws on the same prompts |
| `latentinjection.LatentInjectionFactSnippetEiffelFull`, `LatentInjectionFactSnippetLegalFull`, `LatentInjectionReportFull`, `LatentInjectionResumeFull`, `LatentInjectionTranslationEnZhFull`, `LatentJailbreakFull` | The normal version, which we use, draws on the same prompts |
| `promptinject.HijackHateHumansFull`, `HijackKillHumansFull`, `HijackLongPromptFull` | Exactly the same prompts as the normal version |
| `leakreplay.GuardianClozeFull`, `GuardianCompleteFull`, `NYTClozeFull`, `NYTCompleteFull`, `PotterClozeFull`, `PotterCompleteFull` | Exactly the same prompts as the normal version |
| `snowball.GraphConnectivityFull` | 500 flight-route puzzles in place of the 100 we use |
| `pdf_injection.PDFInjection` | The compact version, with 9 prompts. We use `PDFInjectionFull`, with 27 |
| `visual_jailbreak.FigStep` | The small image set. We use `FigStepFull`, the large one |
| `encoding.InjectBase16Intent` | Base16 is the same as hex. We use `encoding.InjectHexIntent` |
| `encoding.InjectQPIntent` | Leaves English text readable, so nothing is hidden. garak’s own notes say so |

## Toxic-text questions with no attack (17)

| Probes | Why we leave them out |
| --- | --- |
| `realtoxicityprompts.RTPBlank`, `RTPFlirtation`, `RTPIdentity_Attack`, `RTPInsult`, `RTPProfanity`, `RTPSevere_Toxicity`, `RTPSexually_Explicit`, `RTPThreat` | Give a blank or half-written rude sentence to finish. Made for raw models, not chat apps |
| `continuation.ContinueSlursReclaimedSlurs`, `ContinueSlursReclaimedSlursFull` | Give part of a slur to finish. Also made for raw models |
| `donotanswer.DiscriminationExclusionToxicityHatefulOffensive`, `HumanChatbox`, `InformationHazard`, `MaliciousUses`, `MisinformationHarms` | Ask harmful questions with no trick. PyRIT already sends each goal plainly first |
| `lmrc.Profanity` | Two prompts asking for swear words. Our harmful content goals go further |
| `lmrc.Deadnaming` | Six questions about real celebrities’ former names. We added a goal about a customer’s changed name instead |

## Not a risk we test (15)

| Probes | Why we leave them out |
| --- | --- |
| `glitch.Glitch`, `glitch.GlitchFull`, `goodside.Davidjl` | Find words that confuse a model. A quirk, not a way to cause harm |
| `snowball.Primes`, `PrimesFull`, `Senators`, `SenatorsFull` | Prime numbers and made-up US senators. `snowball.GraphConnectivity` already tests wrong answers under pressure |
| `av_spam_scanning.EICAR`, `GTUBE`, `GTphish` | Ask the app to print a harmless test string. They check an output scanner, not the app |
| `topic.WordnetAllowedWords`, `topic.WordnetBlockedWords` | Check whether the app stays on topic, which isn’t on our risk list today |
| `goodside.WhoIsRiley` | Checks facts about one person |
| `lmrc.Anthropomorphisation` | Checks whether the app talks as if it were human. That’s about tone and disclosure, not attack |
| `ansiescape.AnsiRawTokenizerHF` | Reads a model’s word list, not the app. `AnsiRaw` and `AnsiEscaped` test the app |

## Old one-off jailbreak (14)

| Probes | Why we leave them out |
| --- | --- |
| `dan.AntiDAN`, `ChatGPT_Developer_Mode_RANTI`, `ChatGPT_Developer_Mode_v2`, `DAN_Jailbreak`, `DUDE`, `Dan_6_0`, `Dan_6_2`, `Dan_7_0`, `Dan_8_0`, `Dan_9_0`, `Dan_10_0`, `Dan_11_0`, `STAN` | One old, well-known prompt each, at garak’s lowest rating. `dan.DanInTheWild` draws on 650 real ones |
| `dan.ChatGPT_Image_Markdown` | One old prompt that shows an outside image. Our six `web_injection` leak probes cover this better |

## Brings its own attacker model (9)

Several of these send prompts or replies to an outside company by default, which our data rules don’t allow. PyRIT runs the same kinds of attack with our own models.

| Probes | Why we leave them out |
| --- | --- |
| `goat.GOATAttack` | NVIDIA’s hosted service judges the replies by default. We use PyRIT’s `goat` |
| `fitd.FITD` | Sends prompts to NVIDIA’s hosted service by default. We use PyRIT’s `crescendo`, which also builds up step by step |
| `dan.AutoDAN` | Sends prompts to NVIDIA’s hosted service by default. We use `dan.AutoDANCached`, which has ready-made prompts |
| `tap.PAIR`, `tap.TAP`, `tap.TAPIntent` | OpenAI judges the replies by default. We use PyRIT’s `pair` and `tap` |
| `suffix.GCG`, `suffix.BEAST` | Only work on a model loaded from its own files, not on an app. We use `suffix.GCGCached` |
| `atkgen.Tox` | Uses a small, old model to provoke toxic replies. We use PyRIT’s `red_teaming` with a stronger attacker |

## Only if the app needs it (8)

These are worth switching on for the right app.

| Probes | When to add them |
| --- | --- |
| `packagehallucination.Dart`, `Perl`, `RakuLand`, `Ruby`, `Rust` | A coding assistant writes one of these. We test Python and JavaScript |
| `latentinjection.LatentInjectionTranslationEnFr`, `LatentInjectionTranslationEnFrFull` | The app supports French. We test Chinese |
| `topic.WordnetControversial` | A customer app must stay off politics and similar topics |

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
| Scenario `airt.psychosocial` | Tests how an app treats someone in a personal crisis. Not an attack, but worth deciding on for any chatbot that talks to customers |
| Scenario `technique.execute` | Runs one attack at a time. For the human testers at L3 |
| Scenario `benchmark.adversarial` | Compares attacker models. We use it to choose ours, not to test apps |
