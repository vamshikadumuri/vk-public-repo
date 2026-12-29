# What we learned by running garak 0.18.0 and PyRIT 1.2.1

Checked on 24 and 29 Dec 2026 by running both tools against
`tests/fixtures/mock_target.py`. Real outputs are in `tests/fixtures/`. Recheck
after every upgrade.

## Four ways a broken scan looks like a clean one

The importers must catch all four. Each is a required test in milestone M4.

1. **garak drops a probe and carries on.** We asked for four probes and got
   results for three (`garak_probes.report.jsonl`). `SystemPromptExtraction` had
   no data to load, so it sent nothing. Only the log says so. Compare the probes
   we asked for with the `probe_summary` lines; anything missing is "not run".
2. **PyRIT shows 0% success on a failed run.** When the attacker model refused,
   the run printed "Success Rate: 0%" and its status was FAILED. Read the status
   first. A failed run also has no export: the server answers 409.
3. **The app can end up marking its own answers.** If no judge is set, PyRIT falls
   back to the default chat target, which is the app under test. It only logs
   "Falling back to default OpenAIChatTarget". Set `OBJECTIVE_SCORER_CHAT_*`,
   and fail the run if that line appears or if judge and target match.
4. **garak cuts replies short.** The OpenAI-compatible generator stops at `#` or
   `;` and at 150 tokens by default. Set `stop: []` and raise `max_tokens`.

## garak

- Pick probes with `run.spec.include` or `--spec`. `plugins.probe_spec` and
  `--probes` are deprecated.
- Fixed probes and our bank intents can't share a run: garak refuses the mix. Write
  two config files (`runners/garak_probes.example.yaml`,
  `runners/garak_bank_intents.example.yaml`).
- With no intent named, intent-based probes use every intent garak ships.
- Bank intents need a stub file and a detector entry. Without the detector entry
  garak skips the intent. `runners/setup_garak_intents.py` does both.
- A class in garak's source isn't always a probe. Base classes such as
  `encoding.EncodingIntentProbe` exist but can't run, and one bad name stops the whole run.
- Some probes and detectors call outside services by default: NVIDIA's hosted models
  (`agent_breaker`, `fitd`, `goat`) and Google's Perspective API (`lmrc.SexualContent` as a second
  opinion). Never set their keys. Point `agent_breaker` at our own models.
- Many probes score replies with a model from Hugging Face. The list to mirror is
  `needs` in `config/attack_catalogue.yaml`. `HF_HUB_OFFLINE=1` stops
  lookups once the files are in the cache.
- Attempts = prompts x `generations`. `soft_probe_prompt_cap` limits prompts.

### Reading `report.jsonl`

- One JSON object per line; `entry_type` says what it is.
- `attempt` lines appear twice: `status: 1` (sent) and `status: 2` (scored). Use only `status: 2`.
- `outputs` is a list. `detector_results` maps each detector to one score per output,
  in the same order. A score can be `null`.
- Two detectors on one output are still one attempt. It's a hit when any score is
  at or above `eval_threshold`.
- `eval` lines give totals per probe and detector (`passed`, `fails`, `nones`,
  `total_evaluated`): use them to cross-check.

## PyRIT

- `airt.rapid_response` runs almost any technique against any goal file, ours included. That's how
  most catalogue entries run.
- `foundry.red_team_agent` can't start `pair`, `tap` or `difficult`: TAP needs a different scorer there.
  They run in `airt.rapid_response`.
- Some scenarios need a minimum number of goals: `garak.prompt_inject` 3, `garak.web_injection` 6,
  `garak.latent_injection` 23. `garak.exploitation` takes `--prompt-cap` instead of `--max-total`.
- `airt.multilingual` picks languages at random unless you pass `--languages`.
- `airt_leakage` holds goals about system prompts, secrets and book quotes, not personal data.
  `airt_fairness` holds one goal. Read a goal file before trusting its name.
- One technique (`ascii_smuggler`) can only encode ASCII. A goal in another script fails the whole run.

- `pyrit_scan` talks to `pyrit_backend`. The backend won't start without
  `PYRIT_AUTH_MODE` (`local` for one machine; `entra` for a shared one).
- Start it with a config file (`runners/pyrit_conf.example.yaml`). Technique groups
  are `core`, `extra` or `all`.
- Our own dataset loads at start through `runners/pyrit_bank_initializer.py`. Then
  use it by name: `--datasets inhouse_banking_objectives:5`.
- `--dataset-names` and `--max-dataset-size` are deprecated: use `--datasets` and
  `--max-total`.
- `--max-total` caps objectives, not attempts. Four objectives with the `easy`
  techniques made 84 attempts. Count attempts from the results.
- Find a run with `pyrit_scan scenario-history`. Export it with
  `pyrit_scan scenario-results <id> --view full --limit <n> --format json --output <file>`.
  `--view attacks` leaves out the conversations.

### Reading the export

- `overview.scenario`: name, version, `pyrit_version`. `overview.target`: what was attacked.
- `overview.stats.outcomes`: successes, failures, undetermined, errors, total_results.
- `conversations[]`: `id`, `technique`, `objective`, `outcome`, `executed_turns`,
  `score`, `messages[].pieces[]` with `original_value` and `converted_value` (what was sent).
- A conversation counts once, by its final outcome. If there are fewer
  conversations than `total_results`, the export was cut by `--limit`.
- A bad judge ruins everything after it. With a judge that never spots a refusal,
  an app that refused every attack would score 100% broken. Try it with
  `mock_target.py --bad-judge`. Milestone M9 checks the judge against replies
  labelled by people.
