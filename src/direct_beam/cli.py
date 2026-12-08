from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import (
    DirectBeamError,
    InboxStore,
    atomic_json_write,
    build_claim_ack_message,
    build_claim_message,
    build_message,
    config_path,
    default_config,
    load_config,
    validate_config,
)
from .transport import FallbackSpoolTransport, SftpTransport


def _store(config: dict) -> InboxStore:
    return InboxStore(Path(config["state_dir"]).expanduser(), config["limits"]["max_body_bytes"])


def _print(data: object) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True))


def _queue_and_deliver(config: dict, store: InboxStore, message) -> dict[str, str]:
    local = store.save_outbound(message)
    route = "queued"
    if config["transport"]["enabled"]:
        try:
            SftpTransport(config).deliver(local, message.id)
            route = "direct"
        except DirectBeamError:
            fallback = config["fallback_spool"]
            if fallback["enabled"]:
                FallbackSpoolTransport(Path(fallback["directory"])).deliver(local, message.id)
                route = "fallback-spool"
            else:
                raise
    return {"id": message.id, "outbox": str(local), "route": route}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="direct-beam")
    subs = parser.add_subparsers(dest="command", required=True)
    init = subs.add_parser("init", help="create local non-secret configuration")
    init.add_argument("--sender", required=True)
    init.add_argument("--force", action="store_true")
    config = subs.add_parser("config", help="configuration operations")
    config_sub = config.add_subparsers(dest="config_command", required=True)
    config_sub.add_parser("validate")
    subs.add_parser("status")
    send = subs.add_parser("send")
    send.add_argument("--to", required=True)
    body = send.add_mutually_exclusive_group(required=True)
    body.add_argument("--text")
    body.add_argument("--payload-locator")
    send.add_argument("--payload-sha256", help="required with --payload-locator")
    send.add_argument("--content-type", default="text/plain; charset=utf-8")
    claim = subs.add_parser("claim", help="queue a typed resource/path coordination claim")
    claim.add_argument("--to", required=True)
    claim.add_argument("--resource", required=True)
    claim.add_argument("--path-scope", required=True)
    claim.add_argument("--claimant-actor", required=True)
    claim.add_argument("--claimant-host", required=True)
    claim.add_argument("--ttl-seconds", required=True, type=int)
    claim.add_argument("--request-id")
    claim_ack = subs.add_parser("claim-ack", help="queue a typed accept/decline for a claim")
    claim_ack.add_argument("--to", required=True)
    claim_ack.add_argument("--claim-id", required=True)
    claim_ack.add_argument("--request-id", required=True)
    claim_ack.add_argument("--responder-actor", required=True)
    claim_ack.add_argument("--responder-host", required=True)
    decision = claim_ack.add_mutually_exclusive_group(required=True)
    decision.add_argument("--accept", dest="accepted", action="store_true")
    decision.add_argument("--decline", dest="accepted", action="store_false")
    claim_ack.add_argument("--reason", required=True)
    inbox = subs.add_parser("inbox")
    inbox_sub = inbox.add_subparsers(dest="inbox_command", required=True)
    inbox_sub.add_parser("list")
    read = subs.add_parser("read")
    read.add_argument("message_id")
    ack = subs.add_parser("ack")
    ack.add_argument("message_id")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            path = config_path()
            if path.exists() and not args.force:
                raise DirectBeamError(f"configuration already exists: {path}; use --force to replace it")
            atomic_json_write(path, default_config(args.sender))
            _print({"config": str(path), "created": True})
            return 0
        if args.command == "config" and args.config_command == "validate":
            path = config_path()
            raw = json.loads(path.read_text(encoding="utf-8"))
            errors = validate_config(raw)
            _print({"config": str(path), "valid": not errors, "errors": errors})
            return 0 if not errors else 2
        cfg = load_config()
        store = _store(cfg)
        if args.command == "status":
            _print({"sender": cfg["sender"], "state_dir": cfg["state_dir"], "direct_transport_enabled": cfg["transport"]["enabled"], "fallback_enabled": cfg["fallback_spool"]["enabled"], "inbox": len(store.list_inbox()), "outbox": len(list(store.outbox.glob("*.json"))) if store.outbox.exists() else 0})
        elif args.command == "send":
            if args.payload_locator and not args.payload_sha256:
                raise DirectBeamError("--payload-sha256 is required with --payload-locator")
            message = build_message(cfg["sender"], args.to, args.text, content_type=args.content_type, payload_locator=args.payload_locator, payload_sha256=args.payload_sha256)
            if args.text is not None and len(args.text.encode("utf-8")) > cfg["limits"]["max_body_bytes"]:
                raise DirectBeamError("message body exceeds configured maximum")
            _print(_queue_and_deliver(cfg, store, message))
        elif args.command == "claim":
            message = build_claim_message(
                cfg["sender"], args.to, resource=args.resource, path_scope=args.path_scope,
                claimant_actor=args.claimant_actor, claimant_host=args.claimant_host,
                ttl_seconds=args.ttl_seconds, request_id=args.request_id,
            )
            _print(_queue_and_deliver(cfg, store, message))
        elif args.command == "claim-ack":
            message = build_claim_ack_message(
                cfg["sender"], args.to, claim_id=args.claim_id, request_id=args.request_id,
                responder_actor=args.responder_actor, responder_host=args.responder_host,
                accepted=args.accepted, reason=args.reason,
            )
            _print(_queue_and_deliver(cfg, store, message))
        elif args.command == "inbox":
            _print(store.list_inbox())
        elif args.command == "read":
            _print(store.read(args.message_id))
        elif args.command == "ack":
            _print({"ack": str(store.acknowledge(args.message_id, cfg["sender"]))})
        return 0
    except (DirectBeamError, json.JSONDecodeError) as exc:
        print(f"direct-beam: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
