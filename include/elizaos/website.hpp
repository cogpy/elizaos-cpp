#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/website.hpp>. The authoritative flattened hurdcog API remains
// in ../website.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../website.hpp"
