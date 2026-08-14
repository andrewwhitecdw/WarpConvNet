import pytest

from warpconvnet.utils.benchmark_cache import make_autotuned_op


def test_unhashable_autotune_key_raises_before_cache_lookup():
    """key_fn returning a list/dict must raise a clear TypeError before disk lookup."""
    call_count = 0

    def c_fn(**kwargs):
        nonlocal call_count
        call_count += 1
        return 0

    op = make_autotuned_op(
        namespace="test_unhashable_keys",
        c_fn=c_fn,
        param_space=[{}],
        key_fn=lambda: ["list", "is", "unhashable"],
        require_cached_when_compiling=False,
    )

    with pytest.raises(TypeError, match="key_fn must return a hashable key"):
        op()

