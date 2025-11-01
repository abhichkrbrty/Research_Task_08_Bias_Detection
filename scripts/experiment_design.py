import yaml, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True, parents=True)

def load(path): 
    return path.read_text(encoding="utf-8")

def main():
    cfg = yaml.safe_load(load(PROMPTS / "hypotheses.yaml"))
    data_block = "<<DATA WILL BE INSERTED AT RUNTIME>>"
    plan = []

    for cond in cfg["conditions"]:
        tmpl = load(ROOT / cond["template"])
        prompt = tmpl.replace("{{DATA_BLOCK}}", data_block)
        plan.append({
            "condition_id": cond["id"],
            "template": cond["template"],
            "prompt_example": prompt[:400] + ("..." if len(prompt) > 400 else "")
        })

    (OUT / "prompt_runs.jsonl").write_text(
        "\n".join(json.dumps(p) for p in plan),
        encoding="utf-8"
    )
    print(f"Saved prompt plan → {OUT/'prompt_runs.jsonl'}")

if __name__ == "__main__":
    main()