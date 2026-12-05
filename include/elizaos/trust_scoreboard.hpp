#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/trust_scoreboard.hpp>. The authoritative flattened hurdcog API remains
// in ../trust_scoreboard.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../trust_scoreboard.hpp"
