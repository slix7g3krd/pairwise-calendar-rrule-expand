import pytest
import web.rrule as mod

CASES = [
    ("rru_exception_override", (1,)),
    ("rru_tz_anchor", (1,)),
    ("rru_end_compare", (1,)),
    ("rru_source_dedup", (1,)),
    ("rru_reminder_rebuild", (1,)),
    ("rru_cache_invalidate", (1,)),
    ("load_rrule", (1,)),
    ("build_rrule", (1,)),
    ("render_rrule", (1,)),
    ("validate_rrule", (1,)),
    ("metrics_rrule", (1,)),
    ("audit_rrule", (1,)),
    ("fallback_rrule", (1,)),
    ("determinism_rrule", (1,)),
    ("replay_rrule", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
