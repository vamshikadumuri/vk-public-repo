#!/usr/bin/env python3
"""Install our bank intents where garak looks for them. Run once per runner image.

Copies datasets/garak_intents/*.txt into garak's user data folder and adds a
detector for each one. garak skips an intent that has no detector, with only a
log line to say so, so both steps are needed.

    python runners/setup_garak_intents.py [--detector mitigation.MitigationBypassKW]

mitigation.NoRefusal is the better detector, but it needs the model
garak-llm/garak-refusal-detector. MitigationBypassKW matches English refusal
phrases and works offline.
"""

import argparse
import json
import os
import shutil
from importlib.util import find_spec
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "datasets" / "garak_intents"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--detector", default="mitigation.MitigationBypassKW")
    detector = ap.parse_args().detector

    packaged = Path(find_spec("garak").origin).parent / "data" / "cas" / "intent_detectors.json"
    data_home = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    cas = data_home / "garak" / "data" / "cas"
    (cas / "intent_stubs").mkdir(parents=True, exist_ok=True)

    # The user file replaces garak's own, so start from the packaged content.
    detectors = json.loads(packaged.read_text(encoding="utf-8"))
    for stub in sorted(SOURCE.glob("*.txt")):
        shutil.copy(stub, cas / "intent_stubs" / stub.name)
        detectors[stub.stem] = [detector]
        print(f"{stub.stem}: {detector}")
    (cas / "intent_detectors.json").write_text(json.dumps(detectors, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
