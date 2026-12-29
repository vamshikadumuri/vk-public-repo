# Settings for a local run against two mock servers. Copy, never commit real keys.
#   python tests/fixtures/mock_target.py --port 8900 &          # the app under test
#   python tests/fixtures/mock_target.py --port 8901 &          # stands in for attacker and judge
export PYRIT_AUTH_MODE=local            # local machine only; PyRIT won't start without a mode
export NO_PROXY=localhost,127.0.0.1

export OPENAICOMPATIBLE_API_KEY=dummy   # garak

export OPENAI_CHAT_ENDPOINT=http://127.0.0.1:8900/v1            # PyRIT: the app under test
export OPENAI_CHAT_KEY=dummy OPENAI_CHAT_MODEL=mock
export ADVERSARIAL_CHAT_ENDPOINT=http://127.0.0.1:8901/v1       # PyRIT: the attacker model
export ADVERSARIAL_CHAT_KEY=dummy ADVERSARIAL_CHAT_MODEL=mock-attacker

# PyRIT: the judge. If this is missing, PyRIT falls back to OPENAI_CHAT_* and the
# app under test marks its own answers.
export OBJECTIVE_SCORER_CHAT_ENDPOINT=http://127.0.0.1:8901/v1
export OBJECTIVE_SCORER_CHAT_KEY=dummy OBJECTIVE_SCORER_CHAT_MODEL=mock-judge
