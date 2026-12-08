from __future__ import annotations

import hashlib
import json
import os
import re
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath
from typing import Any

CONFIG_SCHEMA = "direct-beam.config/v1"
MESSAGE_SCHEMA = "direct-beam.message/v1"
CLAIM_SCHEMA = "direct-beam.claim/v1"
CLAIM_ACK_SCHEMA = "direct-beam.claim-ack/v1"
CLAIM_CONTENT_TYPE = "application/vnd.direct-beam.claim+json"
CLAIM_ACK_CONTENT_TYPE = "application/vnd.direct-beam.claim-ack+json"
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


class DirectBeamError(RuntimeError):
    """A safe, actionable direct-beam error."""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def config_path() -> Path:
    override = os.environ.get("DIRECT_BEAM_CONFIG")
    if override:
        return Path(override).expanduser()
    base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    return base / "direct-beam" / "config.json"


def default_config(sender: str) -> dict[str, Any]:
    base = config_path().parent
    return {
        "schema": CONFIG_SCHEMA,
        "sender": sender,
        "state_dir": str(base / "state"),
        "transport": {
            "enabled": False,
            "target": "",
            "remote_inbox": "direct-beam/inbox",
            "sftp_command": ["sftp", "-b", "{batch_path}", "{target}"],
            "timeout_seconds": 20,
        },
        "fallback_spool": {"enabled": False, "directory": ""},
        "limits": {"max_body_bytes": 65536},
    }


def atomic_json_write(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".partial")
    with temporary.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def validate_config(config: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if config.get("schema") != CONFIG_SCHEMA:
        errors.append(f"schema must be {CONFIG_SCHEMA}")
    if not isinstance(config.get("sender"), str) or not config["sender"].strip():
        errors.append("sender must be a non-empty string")
    if not isinstance(config.get("state_dir"), str) or not config["state_dir"].strip():
        errors.append("state_dir must be a non-empty local path")
    transport = config.get("transport")
    if not isinstance(transport, dict):
        return errors + ["transport must be an object"]
    if not isinstance(transport.get("enabled"), bool):
        errors.append("transport.enabled must be boolean")
    command = transport.get("sftp_command")
    if not isinstance(command, list) or not command or not all(isinstance(x, str) for x in command):
        errors.append("transport.sftp_command must be a non-empty argv list")
    elif "{batch_path}" not in command or "{target}" not in command:
        errors.append("transport.sftp_command must contain {batch_path} and {target}")
    if not isinstance(transport.get("timeout_seconds"), int) or not 1 <= transport["timeout_seconds"] <= 300:
        errors.append("transport.timeout_seconds must be an integer from 1 to 300")
    if transport.get("enabled") and (not isinstance(transport.get("target"), str) or not transport["target"].strip()):
        errors.append("transport.target is required when direct transport is enabled")
    remote_inbox = transport.get("remote_inbox")
    if not isinstance(remote_inbox, str) or not remote_inbox.strip():
        errors.append("transport.remote_inbox must be a non-empty relative path")
    elif (
        PurePosixPath(remote_inbox).is_absolute()
        or any(part in {"", ".", ".."} for part in PurePosixPath(remote_inbox).parts)
        or "\\" in remote_inbox
        or any(character in remote_inbox for character in ('"', "\r", "\n", "\x00"))
    ):
        errors.append("transport.remote_inbox must be a safe relative POSIX path")
    fallback = config.get("fallback_spool")
    if not isinstance(fallback, dict) or not isinstance(fallback.get("enabled"), bool):
        errors.append("fallback_spool.enabled must be boolean")
    elif fallback["enabled"] and (not isinstance(fallback.get("directory"), str) or not fallback["directory"].strip()):
        errors.append("fallback_spool.directory is required when fallback is enabled")
    limits = config.get("limits")
    maximum = limits.get("max_body_bytes") if isinstance(limits, dict) else None
    if not isinstance(maximum, int) or not 1 <= maximum <= 1_048_576:
        errors.append("limits.max_body_bytes must be an integer from 1 to 1048576")
    return errors


def load_config(path: Path | None = None) -> dict[str, Any]:
    path = path or config_path()
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise DirectBeamError(f"configuration not found: {path}; run 'direct-beam init'") from exc
    except json.JSONDecodeError as exc:
        raise DirectBeamError(f"configuration is not valid JSON: {exc}") from exc
    errors = validate_config(config)
    if errors:
        raise DirectBeamError("invalid configuration: " + "; ".join(errors))
    return config


@dataclass(frozen=True)
class Message:
    envelope: dict[str, Any]

    @property
    def id(self) -> str:
        return self.envelope["id"]

    def as_bytes(self) -> bytes:
        return (json.dumps(self.envelope, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def build_message(
    sender: str,
    recipient: str,
    body: str | None,
    *,
    content_type: str = "text/plain; charset=utf-8",
    payload_locator: str | None = None,
    payload_sha256: str | None = None,
) -> Message:
    if not sender.strip() or not recipient.strip():
        raise DirectBeamError("sender and recipient must be non-empty")
    if (body is None) == (payload_locator is None):
        raise DirectBeamError("provide exactly one of body or payload_locator")
    if body is not None:
        digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    elif payload_sha256 and SHA256_RE.fullmatch(payload_sha256):
        digest = payload_sha256.lower()
    else:
        raise DirectBeamError("payload_sha256 must be a 64-character hexadecimal digest for a payload locator")
    return Message({
        "schema": MESSAGE_SCHEMA,
        "id": str(uuid.uuid4()),
        "sender": sender,
        "recipient": recipient,
        "created_at": utc_now(),
        "content_type": content_type,
        "body": body,
        "payload_locator": payload_locator,
        "sha256": digest,
    })


def _uuid(value: str | None, field: str) -> str:
    if value is None:
        return str(uuid.uuid4())
    try:
        return str(uuid.UUID(value))
    except (ValueError, TypeError, AttributeError) as exc:
        raise DirectBeamError(f"{field} must be a UUID") from exc


def _json_body(payload: dict[str, Any]) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build_claim_message(
    sender: str,
    recipient: str,
    *,
    resource: str,
    path_scope: str,
    claimant_actor: str,
    claimant_host: str,
    ttl_seconds: int,
    request_id: str | None = None,
) -> Message:
    """Create a typed coordination claim inside a regular Direct Beam envelope."""
    if not all(isinstance(value, str) and value.strip() for value in (resource, path_scope, claimant_actor, claimant_host)):
        raise DirectBeamError("resource, path_scope, claimant_actor, and claimant_host must be non-empty")
    if not isinstance(ttl_seconds, int) or not 1 <= ttl_seconds <= 86_400:
        raise DirectBeamError("ttl_seconds must be an integer from 1 to 86400")
    issued_at = utc_now()
    expires_at = (datetime.now(timezone.utc) + timedelta(seconds=ttl_seconds)).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    payload = {
        "schema": CLAIM_SCHEMA,
        "claim_id": str(uuid.uuid4()),
        "request_id": _uuid(request_id, "request_id"),
        "resource": resource,
        "path_scope": path_scope,
        "claimant": {"actor": claimant_actor, "host": claimant_host},
        "issued_at": issued_at,
        "ttl_seconds": ttl_seconds,
        "expires_at": expires_at,
    }
    return build_message(sender, recipient, _json_body(payload), content_type=CLAIM_CONTENT_TYPE)


def build_claim_ack_message(
    sender: str,
    recipient: str,
    *,
    claim_id: str,
    request_id: str,
    responder_actor: str,
    responder_host: str,
    accepted: bool,
    reason: str,
) -> Message:
    """Create a typed accept/decline response bound to one claim and request."""
    if not all(isinstance(value, str) and value.strip() for value in (responder_actor, responder_host, reason)):
        raise DirectBeamError("responder_actor, responder_host, and reason must be non-empty")
    if not isinstance(accepted, bool):
        raise DirectBeamError("accepted must be boolean")
    payload = {
        "schema": CLAIM_ACK_SCHEMA,
        "ack_id": str(uuid.uuid4()),
        "claim_id": _uuid(claim_id, "claim_id"),
        "request_id": _uuid(request_id, "request_id"),
        "responder": {"actor": responder_actor, "host": responder_host},
        "accepted": accepted,
        "reason": reason,
        "acknowledged_at": utc_now(),
    }
    return build_message(sender, recipient, _json_body(payload), content_type=CLAIM_ACK_CONTENT_TYPE)


def _parse_coordination(envelope: dict[str, Any], content_type: str, schema: str) -> dict[str, Any]:
    if envelope.get("content_type") != content_type or not isinstance(envelope.get("body"), str):
        raise DirectBeamError(f"envelope is not {schema}")
    try:
        payload = json.loads(envelope["body"])
    except json.JSONDecodeError as exc:
        raise DirectBeamError(f"{schema} body is not valid JSON") from exc
    errors = validate_claim(payload) if schema == CLAIM_SCHEMA else validate_claim_ack(payload)
    if errors:
        raise DirectBeamError(f"invalid {schema}: " + "; ".join(errors))
    return payload


def validate_claim(payload: dict[str, Any]) -> list[str]:
    required = {"schema", "claim_id", "request_id", "resource", "path_scope", "claimant", "issued_at", "ttl_seconds", "expires_at"}
    errors = [f"missing fields: {', '.join(sorted(required - payload.keys()))}"] if isinstance(payload, dict) and required - payload.keys() else []
    if not isinstance(payload, dict):
        return ["claim must be an object"]
    if payload.get("schema") != CLAIM_SCHEMA:
        errors.append(f"schema must be {CLAIM_SCHEMA}")
    for field in ("claim_id", "request_id"):
        try:
            uuid.UUID(str(payload.get(field)))
        except (ValueError, TypeError, AttributeError):
            errors.append(f"{field} must be a UUID")
    if not all(isinstance(payload.get(field), str) and payload[field].strip() for field in ("resource", "path_scope", "issued_at", "expires_at")):
        errors.append("resource, path_scope, issued_at, and expires_at must be non-empty strings")
    claimant = payload.get("claimant")
    if not isinstance(claimant, dict) or not all(isinstance(claimant.get(field), str) and claimant[field].strip() for field in ("actor", "host")):
        errors.append("claimant.actor and claimant.host must be non-empty strings")
    if not isinstance(payload.get("ttl_seconds"), int) or not 1 <= payload["ttl_seconds"] <= 86_400:
        errors.append("ttl_seconds must be an integer from 1 to 86400")
    return errors


def validate_claim_ack(payload: dict[str, Any]) -> list[str]:
    required = {"schema", "ack_id", "claim_id", "request_id", "responder", "accepted", "reason", "acknowledged_at"}
    errors = [f"missing fields: {', '.join(sorted(required - payload.keys()))}"] if isinstance(payload, dict) and required - payload.keys() else []
    if not isinstance(payload, dict):
        return ["claim acknowledgement must be an object"]
    if payload.get("schema") != CLAIM_ACK_SCHEMA:
        errors.append(f"schema must be {CLAIM_ACK_SCHEMA}")
    for field in ("ack_id", "claim_id", "request_id"):
        try:
            uuid.UUID(str(payload.get(field)))
        except (ValueError, TypeError, AttributeError):
            errors.append(f"{field} must be a UUID")
    responder = payload.get("responder")
    if not isinstance(responder, dict) or not all(isinstance(responder.get(field), str) and responder[field].strip() for field in ("actor", "host")):
        errors.append("responder.actor and responder.host must be non-empty strings")
    if not isinstance(payload.get("accepted"), bool):
        errors.append("accepted must be boolean")
    if not isinstance(payload.get("reason"), str) or not payload["reason"].strip():
        errors.append("reason must be a non-empty string")
    if not isinstance(payload.get("acknowledged_at"), str) or not payload["acknowledged_at"].strip():
        errors.append("acknowledged_at must be a non-empty string")
    return errors


def parse_claim_message(envelope: dict[str, Any]) -> dict[str, Any]:
    return _parse_coordination(envelope, CLAIM_CONTENT_TYPE, CLAIM_SCHEMA)


def parse_claim_ack_message(envelope: dict[str, Any]) -> dict[str, Any]:
    return _parse_coordination(envelope, CLAIM_ACK_CONTENT_TYPE, CLAIM_ACK_SCHEMA)


def validate_message(envelope: dict[str, Any], maximum_body_bytes: int) -> list[str]:
    required = {"schema", "id", "sender", "recipient", "created_at", "content_type", "body", "payload_locator", "sha256"}
    missing = required - envelope.keys()
    errors = [f"missing fields: {', '.join(sorted(missing))}"] if missing else []
    if envelope.get("schema") != MESSAGE_SCHEMA:
        errors.append(f"schema must be {MESSAGE_SCHEMA}")
    try:
        uuid.UUID(str(envelope.get("id")))
    except (ValueError, TypeError, AttributeError):
        errors.append("id must be a UUID")
    if not all(isinstance(envelope.get(key), str) and envelope[key].strip() for key in ("sender", "recipient", "created_at", "content_type", "sha256")):
        errors.append("sender, recipient, created_at, content_type, and sha256 must be non-empty strings")
    if not isinstance(envelope.get("sha256"), str) or not SHA256_RE.fullmatch(envelope["sha256"]):
        errors.append("sha256 must be a 64-character hexadecimal digest")
    body = envelope.get("body")
    locator = envelope.get("payload_locator")
    if (body is None) == (locator is None):
        errors.append("exactly one of body or payload_locator must be present")
    if body is not None:
        if not isinstance(body, str):
            errors.append("body must be UTF-8 text")
        else:
            encoded = body.encode("utf-8")
            if len(encoded) > maximum_body_bytes:
                errors.append("body exceeds configured maximum")
            if hashlib.sha256(encoded).hexdigest() != envelope.get("sha256"):
                errors.append("sha256 does not match body")
    if locator is not None:
        if not isinstance(locator, str) or not locator.strip():
            errors.append("payload_locator must be a non-empty string when body is null")
        elif len(locator.encode("utf-8")) > 4096 or any(character in locator for character in ("\r", "\n", "\x00")):
            errors.append("payload_locator exceeds its limit or contains control characters")
    return errors


class InboxStore:
    def __init__(self, state_dir: Path, maximum_body_bytes: int):
        self.state_dir = state_dir
        self.maximum_body_bytes = maximum_body_bytes
        self.inbox = state_dir / "inbox"
        self.outbox = state_dir / "outbox"
        self.acks = state_dir / "acks"

    def save_outbound(self, message: Message) -> Path:
        errors = validate_message(message.envelope, self.maximum_body_bytes)
        if errors:
            raise DirectBeamError("invalid message: " + "; ".join(errors))
        path = self.outbox / f"{message.id}.json"
        atomic_json_write(path, message.envelope)
        return path

    def import_file(self, source: Path) -> tuple[Path, bool]:
        try:
            envelope = json.loads(source.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise DirectBeamError(f"cannot read envelope {source}: {exc}") from exc
        errors = validate_message(envelope, self.maximum_body_bytes)
        if not errors and envelope.get("content_type") in {CLAIM_CONTENT_TYPE, CLAIM_ACK_CONTENT_TYPE}:
            try:
                if envelope["content_type"] == CLAIM_CONTENT_TYPE:
                    parse_claim_message(envelope)
                else:
                    parse_claim_ack_message(envelope)
            except DirectBeamError as exc:
                errors.append(str(exc))
        if errors:
            raise DirectBeamError("invalid envelope: " + "; ".join(errors))
        path = self.inbox / f"{envelope['id']}.json"
        serial = json.dumps(envelope, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
        if path.exists():
            if path.read_text(encoding="utf-8") == serial:
                return path, False
            raise DirectBeamError(f"message-id collision for {envelope['id']}")
        atomic_json_write(path, envelope)
        return path, True

    def list_inbox(self) -> list[dict[str, Any]]:
        if not self.inbox.exists():
            return []
        result = []
        for path in sorted(self.inbox.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            result.append({key: data.get(key) for key in ("id", "sender", "recipient", "created_at", "content_type")})
        return result

    def read(self, message_id: str) -> dict[str, Any]:
        path = self.inbox / f"{message_id}.json"
        if not path.exists():
            raise DirectBeamError(f"message not found: {message_id}")
        return json.loads(path.read_text(encoding="utf-8"))

    def acknowledge(self, message_id: str, actor: str) -> Path:
        self.read(message_id)
        ack = {"schema": "direct-beam.ack/v1", "message_id": message_id, "actor": actor, "acknowledged_at": utc_now()}
        path = self.acks / f"{message_id}.json"
        atomic_json_write(path, ack)
        return path
