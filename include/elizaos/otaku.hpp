#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/otaku.hpp>. The authoritative flattened hurdcog API remains
// in ../otaku.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../otaku.hpp"
