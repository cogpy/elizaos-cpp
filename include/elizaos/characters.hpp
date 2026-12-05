#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/characters.hpp>. The authoritative flattened hurdcog API remains
// in ../characters.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../characters.hpp"
