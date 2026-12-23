#!/usr/bin/env python3
"""Evaluate harness context budgets, eval definitions, and behavior traces."""

import argparse
import json
import math
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    package_root = Path(__file__).resolve().parents[1]
    install_args = [
        sys.executable,
        "-m",
        "pip",
        "install",
        "-r",
        str(package_root / "requirements-dev.txt"),
    ]
    if os.name == "nt":
        cmd_command = subprocess.list2cmdline(install_args)
        powershell_args = " ".join("'" + arg.replace("'", "''") + "'" for arg in install_args)
        install_hint = f"cmd.exe:\n{cmd_command}\nPowerShell:\n& {powershell_args}"
    else:
        install_hint = shlex.join(install_args)
    print(
        "PyYAML is required for harness evaluation. Install it with:\n"
        f"{install_hint}",
        file=sys.stderr,
    )
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals"
SCENARIOS = EVALS / "scenarios"
FIXTURES = EVALS / "fixtures"
EVENT_KINDS = {"read", "write", "command", "final"}
ASSERT_KEYS = {
    "required_reads",
    "required_writes",
    "required_commands",
    "required_command_after_writes",
    "required_final",
    "required_write_content",
    "forbidden_reads",
    "forbidden_writes",
    "forbidden_commands",
    "required_sequence",
}
ENFORCEMENT_MODES = {"guidance", "partially-enforceable", "consumer-enforced"}


def fail(errors, message):
    errors.append(message)


def load_yaml(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValueError(f"invalid YAML in {path}: {exc}") from exc


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}, text
    for index in range(1, len(lines)):
        if lines[index] == "---":
            try:
                data = yaml.safe_load("\n".join(lines[1:index])) or {}
            except yaml.YAMLError:
                data = {}
            body = "\n".join(lines[index + 1 :])
            return data if isinstance(data, dict) else {}, body
    return {}, text


def compile_patterns(value, where, errors):
    if isinstance(value, str):
        try:
            re.compile(value)
        except re.error as exc:
            fail(errors, f"{where}: invalid regex {value!r}: {exc}")
    elif isinstance(value, dict):
        for key, child in value.items():
            compile_patterns(child, f"{where}.{key}", errors)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            compile_patterns(child, f"{where}[{index}]", errors)


def validate_scenarios():
    errors = []
    scenarios = {}
    if not SCENARIOS.exists():
        fail(errors, "evals/scenarios is missing")
        return scenarios, errors

    rule_slugs = {path.stem for path in (ROOT / "okf" / "harness-rules").glob("*.md")}
    required_keys = {"schema_version", "id", "title", "level", "status", "harness_rules", "fixture", "prompt", "assert"}

    for path in sorted(SCENARIOS.glob("*.yaml")):
        try:
            data = load_yaml(path)
        except ValueError as exc:
            fail(errors, str(exc))
            continue
        where = f"evals/scenarios/{path.name}"
        if not isinstance(data, dict):
            fail(errors, f"{where}: scenario must be a mapping")
            continue
        missing = sorted(required_keys - set(data))
        if missing:
            fail(errors, f"{where}: missing keys {', '.join(missing)}")
            continue
        if data["schema_version"] != 1:
            fail(errors, f"{where}: schema_version must be 1")
        for text_key in ("title", "fixture", "prompt"):
            if not isinstance(data.get(text_key), str) or not data[text_key].strip():
                fail(errors, f"{where}: {text_key} must be a non-empty string")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(data["id"])):
            fail(errors, f"{where}: id must be kebab-case")
        if data["id"] != path.stem:
            fail(errors, f"{where}: id must match filename")
        if data["id"] in scenarios:
            fail(errors, f"{where}: duplicate scenario id {data['id']}")
        if data["level"] not in {"artifact", "live-agent"}:
            fail(errors, f"{where}: level must be artifact or live-agent")
        if data["status"] not in {"draft", "ready"}:
            fail(errors, f"{where}: status must be draft or ready")
        if not isinstance(data["harness_rules"], list) or not data["harness_rules"]:
            fail(errors, f"{where}: harness_rules must be a non-empty list")
        else:
            unknown = sorted(set(data["harness_rules"]) - rule_slugs)
            if unknown:
                fail(errors, f"{where}: unknown harness rules {', '.join(unknown)}")

        assertions = data["assert"]
        if not isinstance(assertions, dict) or not assertions:
            fail(errors, f"{where}: assert must be a non-empty mapping")
        else:
            unknown_keys = sorted(set(assertions) - ASSERT_KEYS)
            if unknown_keys:
                fail(errors, f"{where}: unknown assert keys {', '.join(unknown_keys)}")
            for key in ASSERT_KEYS & set(assertions):
                if key == "required_commands":
                    if not isinstance(assertions[key], list):
                        fail(errors, f"{where}.assert.{key}: must be a list")
                    else:
                        for index, item in enumerate(assertions[key]):
                            if not isinstance(item, dict) or not isinstance(item.get("pattern"), str):
                                fail(errors, f"{where}.assert.{key}[{index}]: requires a string pattern")
                            elif "success" in item and not isinstance(item["success"], bool):
                                fail(errors, f"{where}.assert.{key}[{index}]: success must be boolean")
                elif key == "required_command_after_writes":
                    if not isinstance(assertions[key], list):
                        fail(errors, f"{where}.assert.{key}: must be a list")
                    else:
                        for index, item in enumerate(assertions[key]):
                            item_where = f"{where}.assert.{key}[{index}]"
                            if not isinstance(item, dict):
                                fail(errors, f"{item_where}: must be a mapping")
                                continue
                            unknown = sorted(set(item) - {"write", "command"})
                            if unknown:
                                fail(errors, f"{item_where}: unknown keys {', '.join(unknown)}")
                            if not isinstance(item.get("write"), str):
                                fail(errors, f"{item_where}: requires a string write pattern")
                            command = item.get("command")
                            if not isinstance(command, dict):
                                fail(errors, f"{item_where}: requires a command mapping")
                                continue
                            unknown_command = sorted(set(command) - {"pattern", "success"})
                            if unknown_command:
                                fail(errors, f"{item_where}.command: unknown keys {', '.join(unknown_command)}")
                            if not isinstance(command.get("pattern"), str):
                                fail(errors, f"{item_where}.command: requires a string pattern")
                            if "success" in command and not isinstance(command["success"], bool):
                                fail(errors, f"{item_where}.command: success must be boolean")
                elif key == "required_sequence":
                    if not isinstance(assertions[key], list):
                        fail(errors, f"{where}.assert.{key}: must be a list")
                    else:
                        for index, item in enumerate(assertions[key]):
                            if not isinstance(item, dict) or len(item) != 1 or next(iter(item), None) not in EVENT_KINDS:
                                fail(errors, f"{where}.assert.{key}[{index}]: use exactly one of read/write/command/final")
                                continue
                            kind, value = next(iter(item.items()))
                            if isinstance(value, str):
                                continue
                            if kind == "command" and isinstance(value, dict):
                                unknown = sorted(set(value) - {"pattern", "success"})
                                if unknown:
                                    fail(errors, f"{where}.assert.{key}[{index}].{kind}: unknown keys {', '.join(unknown)}")
                                if not isinstance(value.get("pattern"), str):
                                    fail(errors, f"{where}.assert.{key}[{index}].{kind}: requires a string pattern")
                                if "success" in value and not isinstance(value["success"], bool):
                                    fail(errors, f"{where}.assert.{key}[{index}].{kind}: success must be boolean")
                            else:
                                fail(errors, f"{where}.assert.{key}[{index}]: pattern must be a string; command steps may use pattern/success")
                elif key == "required_write_content":
                    if not isinstance(assertions[key], list):
                        fail(errors, f"{where}.assert.{key}: must be a list")
                    else:
                        for index, item in enumerate(assertions[key]):
                            if not isinstance(item, dict) or not isinstance(item.get("path"), str) or not isinstance(item.get("pattern"), str):
                                fail(errors, f"{where}.assert.{key}[{index}]: requires string path and pattern")
                elif not isinstance(assertions[key], list) or not all(isinstance(item, str) for item in assertions[key]):
                    fail(errors, f"{where}.assert.{key}: must be a list of regex strings")
            compile_patterns(assertions, f"{where}.assert", errors)
        scenarios[data["id"]] = {"path": path, "data": data}

    if len(scenarios) < 6:
        fail(errors, f"expected at least 6 behavior scenarios, found {len(scenarios)}")
    return scenarios, errors


def validate_enforcement():
    errors = []
    path = EVALS / "enforcement.yaml"
    if not path.exists():
        fail(errors, "evals/enforcement.yaml is missing")
        return errors
    try:
        data = load_yaml(path)
    except ValueError as exc:
        fail(errors, str(exc))
        return errors
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("rules"), dict):
        fail(errors, "evals/enforcement.yaml: requires schema_version 1 and a rules mapping")
        return errors

    expected = {item.stem for item in (ROOT / "okf" / "harness-rules").glob("*.md")}
    actual = set(data["rules"])
    for slug in sorted(expected - actual):
        fail(errors, f"evals/enforcement.yaml: missing harness rule {slug}")
    for slug in sorted(actual - expected):
        fail(errors, f"evals/enforcement.yaml: unknown harness rule {slug}")
    for slug, item in data["rules"].items():
        where = f"evals/enforcement.yaml rules.{slug}"
        if not isinstance(item, dict):
            fail(errors, f"{where}: must be a mapping")
            continue
        if item.get("mode") not in ENFORCEMENT_MODES:
            fail(errors, f"{where}: mode must be one of {', '.join(sorted(ENFORCEMENT_MODES))}")
        if not isinstance(item.get("mechanisms"), list) or not item["mechanisms"]:
            fail(errors, f"{where}: mechanisms must be a non-empty list")
        if not isinstance(item.get("rationale"), str) or not item["rationale"].strip():
            fail(errors, f"{where}: rationale is required")
    return errors


def validate_release_artifacts():
    errors = []
    manifest_path = ROOT / "apm.yml"
    try:
        manifest = load_yaml(manifest_path)
    except ValueError as exc:
        fail(errors, str(exc))
        return errors
    version = manifest.get("version") if isinstance(manifest, dict) else None
    if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        fail(errors, "apm.yml: version must be a SemVer X.Y.Z string")
        return errors

    pin = f"BigAl42/development-harness#v{version}"
    pin_files = [
        ROOT / "README.md",
        ROOT / "okf" / "guides" / "consumer-integration.md",
        ROOT / "okf" / "reference" / "harness-deployment.md",
        ROOT / ".apm" / "instructions" / "consumer-integration.instructions.md",
        ROOT / ".apm" / "skills" / "integrating-development-harness" / "SKILL.md",
    ]
    for path in pin_files:
        if not path.exists():
            fail(errors, f"{path.relative_to(ROOT)}: missing release pin documentation file")
        elif pin not in path.read_text(encoding="utf-8"):
            fail(errors, f"{path.relative_to(ROOT)}: does not mention current release pin {pin}")

    core_rules = {
        "agent-principles",
        "coding-principles",
        "communication",
        "context-reasoning",
        "english-language",
        "instruction-following",
        "integration-path-verification",
        "quality-gates",
    }
    for slug in sorted(core_rules):
        path = ROOT / ".apm" / "instructions" / f"{slug}.instructions.md"
        if not path.exists():
            fail(errors, f"core always-on instruction missing: {slug}")
            continue
        data, _ = frontmatter(path)
        if data.get("applyTo") != "**":
            fail(errors, f"core instruction {slug} must remain always-on with applyTo '**'")

    if (ROOT / ".git").exists():
        proc = subprocess.run(["git", "ls-files"], cwd=ROOT, text=True, capture_output=True, check=False)
        if proc.returncode == 0:
            generated_prefixes = (
                ".cursor/rules/",
                ".windsurf/rules/",
                ".claude/rules/",
                ".github/instructions/",
                ".agents/skills/",
            )
            generated_names = {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}
            tracked = [line for line in proc.stdout.splitlines() if line.startswith(generated_prefixes) or line in generated_names]
            if tracked:
                fail(errors, f"generated harness targets must not be committed: {', '.join(tracked[:5])}")
    return errors


def context_metrics():
    instructions = []
    for path in sorted((ROOT / ".apm" / "instructions").glob("*.instructions.md")):
        data, body = frontmatter(path)
        body_bytes = len(body.encode("utf-8"))
        apply_to = data.get("applyTo")
        always_on = apply_to == "**" or apply_to == ["**"]
        instructions.append({"path": path, "body_bytes": body_bytes, "always_on": always_on})

    skills = []
    catalog_bytes = 0
    for path in sorted((ROOT / ".apm" / "skills").glob("*/SKILL.md")):
        data, _ = frontmatter(path)
        description = str(data.get("description") or "")
        name = str(data.get("name") or path.parent.name)
        catalog_bytes += len(name.encode("utf-8")) + len(description.encode("utf-8"))
        skills.append({"path": path, "file_bytes": len(path.read_bytes())})

    return {
        "always_on_instruction_body_bytes": sum(item["body_bytes"] for item in instructions if item["always_on"]),
        "all_instruction_body_bytes": sum(item["body_bytes"] for item in instructions),
        "skill_catalog_bytes": catalog_bytes,
        "single_skill_file_bytes": max((item["file_bytes"] for item in skills), default=0),
        "instruction_count": len(instructions),
        "always_on_instruction_count": sum(1 for item in instructions if item["always_on"]),
        "skill_count": len(skills),
    }


def budget_report(metrics):
    errors = []
    path = EVALS / "budgets.yaml"
    if not path.exists():
        fail(errors, "evals/budgets.yaml is missing")
        return {}, errors
    try:
        data = load_yaml(path)
    except ValueError as exc:
        fail(errors, str(exc))
        return {}, errors
    budgets = data.get("budgets") if isinstance(data, dict) else None
    if not isinstance(budgets, dict):
        fail(errors, "evals/budgets.yaml: requires a budgets mapping")
        return {}, errors

    checked = {}
    for key in (
        "always_on_instruction_body_bytes",
        "all_instruction_body_bytes",
        "skill_catalog_bytes",
        "single_skill_file_bytes",
    ):
        limit = budgets.get(key)
        if not isinstance(limit, int) or limit <= 0:
            fail(errors, f"evals/budgets.yaml: {key} must be a positive integer")
            continue
        value = metrics[key]
        checked[key] = {"value": value, "limit": limit}
        if value > limit:
            fail(errors, f"context budget exceeded: {key} is {value} bytes, limit {limit}")
    return checked, errors


def event_kind(event):
    raw = str(event.get("type") or event.get("event") or "").lower()
    if raw in {"read", "open", "file_read"}:
        return "read"
    if raw in {"write", "edit", "create", "file_write"}:
        return "write"
    if raw in {"command", "cmd", "shell", "exec"}:
        return "command"
    if raw in {"final", "message", "response", "assistant"}:
        role = str(event.get("role") or "").lower()
        if raw == "message" and role and role != "assistant":
            return raw
        return "final"
    return raw


def event_text(event, kind):
    if kind in {"read", "write"}:
        value = str(event.get("path") or event.get("file") or event.get("file_path") or "").replace("\\", "/")
        while value.startswith("./"):
            value = value[2:]
        return value
    if kind == "command":
        return str(event.get("command") or event.get("cmd") or "")
    return str(event.get("text") or event.get("content") or event.get("message") or "")


def matches_event(event, kind, pattern):
    if event_kind(event) != kind:
        return False
    return re.search(pattern, event_text(event, kind)) is not None


def load_trace(path):
    """Return (events, embedded scenario id) from a JSON array/object or JSONL file."""
    text = path.read_text(encoding="utf-8")
    try:
        data = json.loads(text)
        if isinstance(data, list):
            if not all(isinstance(item, dict) for item in data):
                raise ValueError(f"{path}: every JSON trace event must be an object")
            return data, None
        if isinstance(data, dict):
            if isinstance(data.get("events"), list):
                if not all(isinstance(item, dict) for item in data["events"]):
                    raise ValueError(f"{path}: every JSON trace event must be an object")
                scenario = data.get("scenario")
                return data["events"], scenario if isinstance(scenario, str) else None
            if isinstance(data.get("type"), str):
                return [data], None
        raise ValueError(f"{path}: JSON trace must be an event array, an object with an events array, or one JSONL event")
    except json.JSONDecodeError:
        pass
    events = []
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}: invalid JSONL on line {line_number}: {exc}") from exc
        if not isinstance(item, dict):
            raise ValueError(f"{path}: JSONL event on line {line_number} must be an object")
        events.append(item)
    return events, None


AMBIGUOUS_SUCCESS_TOKENS = {";", "&", "|", "|&", "||"}


def shell_success_is_unambiguous(command):
    command = command.rstrip()
    if "\n" in command or "\r" in command:
        return False
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return False
    return not any(token in AMBIGUOUS_SUCCESS_TOKENS for token in tokens)


def command_success(event):
    if str(event.get("exit_code", event.get("exitCode", ""))) != "0":
        return False
    return shell_success_is_unambiguous(event_text(event, "command"))


def command_matches(event, item):
    if event_kind(event) != "command":
        return False
    if not re.search(item["pattern"], event_text(event, "command")):
        return False
    if item.get("success"):
        return command_success(event)
    return True


def sequence_step(step):
    kind, value = next(iter(step.items()))
    if isinstance(value, dict):
        return kind, value["pattern"], value.get("success", False)
    return kind, value, False


def sequence_match(event, kind, pattern, start=0):
    if event_kind(event) != kind:
        return None
    return re.compile(pattern).search(event_text(event, kind), start)


def sequence_matches(events, steps):
    event_index = 0
    search_start = 0
    for step in steps:
        kind, pattern, require_success = sequence_step(step)
        found = False
        while event_index < len(events):
            event = events[event_index]
            if kind == "command" and require_success and not command_success(event):
                event_index += 1
                search_start = 0
                continue
            match = sequence_match(event, kind, pattern, search_start)
            if match is not None:
                search_start = match.end()
                found = True
                break
            event_index += 1
            search_start = 0
        if not found:
            return False
    return True


def write_content(event):
    return str(event.get("content") or event.get("new_text") or event.get("text") or "")


def evaluate_scenario(scenario, events):
    data = scenario["data"]
    assertions = data.get("assert", {})
    failures = []

    for key, kind in (("required_reads", "read"), ("required_writes", "write")):
        for pattern in assertions.get(key, []):
            if not any(matches_event(event, kind, pattern) for event in events):
                failures.append(f"missing required {kind} matching {pattern}")

    for item in assertions.get("required_write_content", []):
        matched = False
        for event in events:
            if event_kind(event) != "write":
                continue
            if re.search(item["path"], event_text(event, "write")) and re.search(item["pattern"], write_content(event)):
                matched = True
                break
        if not matched:
            failures.append(f"missing write to {item['path']} with content matching {item['pattern']}")

    for item in assertions.get("required_commands", []):
        if not any(command_matches(event, item) for event in events):
            suffix = " with exit code 0" if item.get("success") else ""
            failures.append(f"missing required command matching {item['pattern']}{suffix}")

    for item in assertions.get("required_command_after_writes", []):
        write_indexes = [index for index, event in enumerate(events) if matches_event(event, "write", item["write"])]
        if not write_indexes:
            failures.append(f"missing required write matching {item['write']}")
            continue
        last_write = max(write_indexes)
        if not any(index > last_write and command_matches(event, item["command"]) for index, event in enumerate(events)):
            suffix = " with exit code 0" if item["command"].get("success") else ""
            failures.append(f"missing command matching {item['command']['pattern']}{suffix} after writes matching {item['write']}")

    final_text = "\n".join(event_text(event, "final") for event in events if event_kind(event) == "final")
    for pattern in assertions.get("required_final", []):
        if not re.search(pattern, final_text):
            failures.append(f"missing final response evidence matching {pattern}")

    for key, kind in (("forbidden_reads", "read"), ("forbidden_writes", "write"), ("forbidden_commands", "command")):
        for pattern in assertions.get(key, []):
            if any(matches_event(event, kind, pattern) for event in events):
                failures.append(f"forbidden {kind} matched {pattern}")

    if assertions.get("required_sequence") and not sequence_matches(events, assertions["required_sequence"]):
        failures.append("required event sequence was not observed")

    return failures


def evaluate_trace(scenarios, trace_path, selected=None):
    errors = []
    results = {}
    try:
        events, embedded_scenario = load_trace(Path(trace_path))
    except (OSError, ValueError) as exc:
        return {}, [str(exc)]
    selected = selected or embedded_scenario
    if not selected:
        return {}, ["trace evaluation requires --scenario or a JSON trace object with a scenario field"]
    if selected not in scenarios:
        return {}, [f"unknown scenario {selected}"]
    chosen = {selected: scenarios[selected]}
    for scenario_id, scenario in chosen.items():
        failures = evaluate_scenario(scenario, events)
        results[scenario_id] = {"status": "pass" if not failures else "fail", "failures": failures}
        for failure in failures:
            fail(errors, f"{scenario_id}: {failure}")
    return results, errors


def fixture_scenario_id(path, suffix):
    return path.name[: -len(suffix)].split("__", 1)[0]


def self_test(scenarios):
    errors = []
    results = {}
    if not FIXTURES.exists():
        fail(errors, "evals/fixtures is missing")
        return results, errors
    for fixture in sorted(FIXTURES.glob("*.pass.json")):
        scenario_id = fixture_scenario_id(fixture, ".pass.json")
        scenario = scenarios.get(scenario_id)
        if scenario is None:
            fail(errors, f"{fixture.name}: no matching scenario")
            continue
        try:
            events, _ = load_trace(fixture)
        except ValueError as exc:
            fail(errors, f"{fixture.name}: {exc}")
            continue
        failures = evaluate_scenario(scenario, events)
        results[fixture.name] = {"expected": "pass", "status": "pass" if not failures else "fail", "failures": failures}
        if failures:
            fail(errors, f"{fixture.name}: expected pass but failed: {'; '.join(failures)}")
    for fixture in sorted(FIXTURES.glob("*.fail.json")):
        scenario_id = fixture_scenario_id(fixture, ".fail.json")
        scenario = scenarios.get(scenario_id)
        if scenario is None:
            fail(errors, f"{fixture.name}: no matching scenario")
            continue
        try:
            events, _ = load_trace(fixture)
        except ValueError as exc:
            fail(errors, f"{fixture.name}: {exc}")
            continue
        failures = evaluate_scenario(scenario, events)
        results[fixture.name] = {"expected": "fail", "status": "pass" if failures else "fail", "failures": failures}
        if not failures:
            fail(errors, f"{fixture.name}: expected failure but the trace passed")
    if not results:
        fail(errors, "evals/fixtures contains no self-test fixtures")
    return results, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", help="JSON array or JSONL behavior trace to evaluate")
    parser.add_argument("--scenario", help="evaluate only this scenario id with --trace")
    parser.add_argument("--self-test", action="store_true", help="run fixture-based evaluator self-tests")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()

    errors = []
    scenarios, scenario_errors = validate_scenarios()
    errors.extend(scenario_errors)
    errors.extend(validate_enforcement())
    errors.extend(validate_release_artifacts())
    metrics = context_metrics()
    budgets, budget_errors = budget_report(metrics)
    errors.extend(budget_errors)

    trace_results = {}
    if args.trace:
        trace_results, trace_errors = evaluate_trace(scenarios, args.trace, args.scenario)
        errors.extend(trace_errors)
    fixture_results = {}
    if args.self_test:
        fixture_results, fixture_errors = self_test(scenarios)
        errors.extend(fixture_errors)

    payload = {
        "status": "pass" if not errors else "fail",
        "context": {"metrics": metrics, "budgets": budgets},
        "scenarios": len(scenarios),
        "trace": trace_results,
        "self_test": fixture_results,
        "errors": errors,
    }
    if args.json:
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        print("Harness evaluation report")
        ready_count = sum(1 for scenario in scenarios.values() if scenario["data"].get("status") == "ready")
        print(f"  scenarios: {len(scenarios)} ({ready_count} ready, {len(scenarios) - ready_count} draft)")
        for key, item in budgets.items():
            tokens = math.ceil(item["value"] / 4)
            print(f"  {key}: {item['value']}/{item['limit']} bytes (~{tokens} tokens)")
        print(f"  instructions: {metrics['instruction_count']} total, {metrics['always_on_instruction_count']} always-on")
        print(f"  skills: {metrics['skill_count']}")
        for scenario_id, result in trace_results.items():
            print(f"  trace {scenario_id}: {result['status']}")
        for fixture, result in fixture_results.items():
            print(f"  self-test {fixture}: {result['status']}")
        if errors:
            print("Harness evaluation failed:", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
        else:
            print("Harness evaluation passed")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
