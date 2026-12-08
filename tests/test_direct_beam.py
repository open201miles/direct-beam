import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from direct_beam.core import (
    CLAIM_ACK_CONTENT_TYPE,
    CLAIM_CONTENT_TYPE,
    InboxStore,
    build_claim_ack_message,
    build_claim_message,
    build_message,
    default_config,
    parse_claim_ack_message,
    parse_claim_message,
    validate_config,
    validate_message,
)
from direct_beam.transport import FallbackSpoolTransport


class FakeTransport:
    def __init__(self):
        self.deliveries = []

    def deliver(self, local_message, message_id):
        self.deliveries.append((local_message, message_id))


class DirectBeamTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.store = InboxStore(self.root / "state", 1024)

    def tearDown(self):
        self.temp.cleanup()

    def test_message_has_required_integrity_fields(self):
        message = build_message("sender", "recipient", "Grüße")
        self.assertEqual([], validate_message(message.envelope, 1024))
        self.assertEqual("direct-beam.message/v1", message.envelope["schema"])

    def test_fake_transport_receives_queued_envelope(self):
        message = build_message("sender", "recipient", "hello")
        outbound = self.store.save_outbound(message)
        transport = FakeTransport()
        transport.deliver(outbound, message.id)
        self.assertEqual([(outbound, message.id)], transport.deliveries)

    def test_payload_locator_requires_digest(self):
        message = build_message("sender", "recipient", None, payload_locator="payload/42", payload_sha256="a" * 64)
        self.assertIsNone(message.envelope["body"])
        self.assertEqual([], validate_message(message.envelope, 1024))

    def test_typed_claim_names_resource_scope_actor_host_and_expiry(self):
        message = build_claim_message(
            "sender", "recipient", resource="skills-library", path_scope="skills/dev",
            claimant_actor="codex", claimant_host="host-alpha", ttl_seconds=300,
        )
        payload = parse_claim_message(message.envelope)
        self.assertEqual(CLAIM_CONTENT_TYPE, message.envelope["content_type"])
        self.assertEqual("skills-library", payload["resource"])
        self.assertEqual("skills/dev", payload["path_scope"])
        self.assertEqual("codex", payload["claimant"]["actor"])
        self.assertEqual(300, payload["ttl_seconds"])
        self.assertTrue(payload["expires_at"].endswith("Z"))

    def test_typed_claim_ack_binds_request_and_claim_with_decision_reason(self):
        claim = build_claim_message(
            "sender", "recipient", resource="skills-library", path_scope="skills/dev",
            claimant_actor="codex", claimant_host="host-alpha", ttl_seconds=300,
        )
        request_id = parse_claim_message(claim.envelope)["request_id"]
        ack = build_claim_ack_message(
            "recipient", "sender", claim_id=parse_claim_message(claim.envelope)["claim_id"], request_id=request_id,
            responder_actor="claude", responder_host="host-beta", accepted=False, reason="scope is already claimed",
        )
        payload = parse_claim_ack_message(ack.envelope)
        self.assertEqual(CLAIM_ACK_CONTENT_TYPE, ack.envelope["content_type"])
        self.assertEqual(request_id, payload["request_id"])
        self.assertFalse(payload["accepted"])
        self.assertEqual("scope is already claimed", payload["reason"])

    def test_claim_rejects_unsafe_ttl_and_ack_requires_reason(self):
        with self.assertRaisesRegex(RuntimeError, "ttl_seconds"):
            build_claim_message("s", "r", resource="x", path_scope="y", claimant_actor="a", claimant_host="h", ttl_seconds=0)
        with self.assertRaisesRegex(RuntimeError, "reason"):
            build_claim_ack_message("s", "r", claim_id="00000000-0000-0000-0000-000000000001", request_id="00000000-0000-0000-0000-000000000002", responder_actor="a", responder_host="h", accepted=True, reason="")

    def test_inbox_rejects_malformed_typed_claim_after_envelope_validation(self):
        message = build_claim_message(
            "sender", "recipient", resource="skills-library", path_scope="skills/dev",
            claimant_actor="codex", claimant_host="host-alpha", ttl_seconds=300,
        )
        payload = json.loads(message.envelope["body"])
        payload["ttl_seconds"] = 0
        message.envelope["body"] = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        message.envelope["sha256"] = hashlib.sha256(message.envelope["body"].encode("utf-8")).hexdigest()
        outbound = self.store.save_outbound(message)
        with self.assertRaisesRegex(RuntimeError, "ttl_seconds"):
            self.store.import_file(outbound)

    def test_inbox_import_is_idempotent(self):
        message = build_message("sender", "recipient", "hello")
        outbound = self.store.save_outbound(message)
        first, created = self.store.import_file(outbound)
        second, repeated = self.store.import_file(outbound)
        self.assertTrue(created)
        self.assertFalse(repeated)
        self.assertEqual(first, second)

    def test_fallback_spool_is_atomic_file_transport(self):
        message = build_message("sender", "recipient", "hello")
        outbound = self.store.save_outbound(message)
        spool = self.root / "fallback"
        FallbackSpoolTransport(spool).deliver(outbound, message.id)
        self.assertEqual(message.envelope, json.loads((spool / f"{message.id}.json").read_text(encoding="utf-8")))

    def test_default_config_is_secret_free_and_disabled(self):
        config = default_config("host")
        self.assertFalse(config["transport"]["enabled"])
        self.assertFalse(config["fallback_spool"]["enabled"])
        self.assertEqual([], validate_config(config))

    def test_sftp_remote_path_rejects_batch_injection_characters(self):
        config = default_config("host")
        config["transport"]["remote_inbox"] = 'direct-beam/inbox"\nrm injected'
        self.assertTrue(any("safe relative POSIX path" in item for item in validate_config(config)))

    def test_imported_locator_requires_valid_digest(self):
        message = build_message("sender", "recipient", None, payload_locator="payload/42", payload_sha256="a" * 64)
        message.envelope["sha256"] = "not-a-digest"
        self.assertTrue(any("64-character" in item for item in validate_message(message.envelope, 1024)))


if __name__ == "__main__":
    unittest.main()
