#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/elizaos_github_io.hpp>. The authoritative flattened hurdcog API remains
// in ../elizaos_github_io.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../elizaos_github_io.hpp"
