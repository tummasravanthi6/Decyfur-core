class ExtensionRejectedError(Exception):
    pass


class ExtensionSpec:
    def __init__(
        self,
        name,
        adds_context=False,
        adds_signal=False,
        modifies_core_semantics=False,
        touches_invariants=False,
        required_tests=None,
    ):
        self.name = name
        self.adds_context = adds_context
        self.adds_signal = adds_signal
        self.modifies_core_semantics = modifies_core_semantics
        self.touches_invariants = touches_invariants
        self.required_tests = required_tests or []


def enforce_extension_contract(ext):
    if ext.modifies_core_semantics:
        raise ExtensionRejectedError("core semantics are frozen")

    if ext.touches_invariants:
        raise ExtensionRejectedError("invariants are immutable")

    if not ext.required_tests:
        raise ExtensionRejectedError("extensions must include tests")

    return True
